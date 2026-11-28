"""
Rigorous Information Retrieval (IR) Evaluation Suite for Classical Tamil Literature Reasoner.

Reuses the repository's existing retrieval pipelines:
1. BM25 (BM25Retriever)
2. Dense (VectorStore / FAISSVectorIndex)
3. Hybrid RRF (HybridRetriever)
4. GraphRAG (GraphRetriever / GraphHybridSearchService)
5. Proposed Pipeline (HybridRAGPipeline / hybrid_rag_pipeline)

Evaluates on standardized Cranfield metrics:
- P@5, P@10 (Precision at k)
- R@10 (Recall at 10)
- F1@10 (Harmonic mean of P@10 and R@10)
- MRR (Mean Reciprocal Rank of first relevant passage)
- nDCG@10 (Normalized Discounted Cumulative Gain at 10)

Statistical significance:
- Non-parametric bootstrap resampling (B=1000) for 95% Confidence Intervals (fixed seed: 42).

Outputs:
- JSON: Per-query rankings, metrics, aggregates, and 95% bootstrap CIs.
- CSV: Aggregate metrics across all systems.
- LaTeX tables: Main table matching exact journal specification + Supplementary table with 95% CIs.

Scientific Validity Safeguard:
- Fails safely with a clear, transparent report if ground-truth relevance annotations
  (qrels) are missing or incomplete. Never fabricates metric values or substitutes latency/similarity.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Union

# Set random seed default for reproducible bootstrap resampling
DEFAULT_BOOTSTRAP_SEED = 42
DEFAULT_BOOTSTRAP_ITERATIONS = 1000


# =============================================================================
# Mathematical Metric Definitions
# =============================================================================

def precision_at_k(ranked_doc_ids: Sequence[str], relevant_doc_ids: Set[str], k: int) -> float:
    """
    Computes Precision at k (P@k):
        P@k = |{retrieved items in top k} ∩ {relevant items}| / k
    """
    if k <= 0:
        raise ValueError(f"k must be positive, got {k}")
    if not ranked_doc_ids or not relevant_doc_ids:
        return 0.0

    top_k = ranked_doc_ids[:k]
    rel_count = sum(1 for doc_id in top_k if doc_id in relevant_doc_ids)
    return rel_count / float(k)


def recall_at_k(ranked_doc_ids: Sequence[str], relevant_doc_ids: Set[str], k: int) -> float:
    """
    Computes Recall at k (R@k):
        R@k = |{retrieved items in top k} ∩ {relevant items}| / |{relevant items}|
    """
    if k <= 0:
        raise ValueError(f"k must be positive, got {k}")
    if not ranked_doc_ids or not relevant_doc_ids:
        return 0.0

    top_k = ranked_doc_ids[:k]
    rel_count = sum(1 for doc_id in top_k if doc_id in relevant_doc_ids)
    return rel_count / float(len(relevant_doc_ids))


def f1_at_k(ranked_doc_ids: Sequence[str], relevant_doc_ids: Set[str], k: int) -> float:
    """
    Computes F1 at k (F1@k):
        F1@k = 2 * (P@k * R@k) / (P@k + R@k)
    """
    p = precision_at_k(ranked_doc_ids, relevant_doc_ids, k)
    r = recall_at_k(ranked_doc_ids, relevant_doc_ids, k)
    if (p + r) == 0.0:
        return 0.0
    return 2.0 * (p * r) / (p + r)


def reciprocal_rank(ranked_doc_ids: Sequence[str], relevant_doc_ids: Set[str]) -> float:
    """
    Computes Reciprocal Rank (RR):
        RR = 1 / rank_of_first_relevant_document (1-based)
        RR = 0.0 if no relevant document is retrieved.
    """
    if not ranked_doc_ids or not relevant_doc_ids:
        return 0.0

    for rank_idx, doc_id in enumerate(ranked_doc_ids, start=1):
        if doc_id in relevant_doc_ids:
            return 1.0 / float(rank_idx)
    return 0.0


def dcg_at_k(
    ranked_doc_ids: Sequence[str],
    relevance_grades: Dict[str, float],
    k: int,
) -> float:
    """
    Computes Discounted Cumulative Gain at k (DCG@k):
        DCG@k = sum_{i=1}^k (2^{rel_i} - 1) / log_2(i + 1)
    """
    if k <= 0:
        raise ValueError(f"k must be positive, got {k}")
    if not ranked_doc_ids or not relevance_grades:
        return 0.0

    dcg = 0.0
    for rank_idx, doc_id in enumerate(ranked_doc_ids[:k], start=1):
        rel = float(relevance_grades.get(doc_id, 0.0))
        if rel > 0:
            dcg += (math.pow(2.0, rel) - 1.0) / math.log2(rank_idx + 1.0)
    return dcg


def ndcg_at_k(
    ranked_doc_ids: Sequence[str],
    relevance_grades: Dict[str, float],
    k: int,
) -> float:
    """
    Computes Normalized Discounted Cumulative Gain at k (nDCG@k):
        nDCG@k = DCG@k / IDCG@k
    """
    if k <= 0:
        raise ValueError(f"k must be positive, got {k}")
    if not ranked_doc_ids or not relevance_grades:
        return 0.0

    actual_dcg = dcg_at_k(ranked_doc_ids, relevance_grades, k)
    if actual_dcg == 0.0:
        return 0.0

    ideal_grades = sorted([g for g in relevance_grades.values() if g > 0], reverse=True)[:k]
    if not ideal_grades:
        return 0.0

    idcg = sum((math.pow(2.0, g) - 1.0) / math.log2(i + 1.0) for i, g in enumerate(ideal_grades, start=1))
    if idcg <= 0.0:
        return 0.0

    return actual_dcg / idcg


# =============================================================================
# Bootstrap Confidence Intervals (95% CI)
# =============================================================================

def bootstrap_ci(
    values: List[float],
    confidence_level: float = 0.95,
    num_samples: int = DEFAULT_BOOTSTRAP_ITERATIONS,
    seed: int = DEFAULT_BOOTSTRAP_SEED,
) -> Tuple[float, float, float]:
    """
    Computes non-parametric bootstrap confidence interval by resampling queries with replacement.
    """
    if not values:
        return 0.0, 0.0, 0.0

    n = len(values)
    mean_val = float(sum(values) / n)
    if n == 1 or len(set(values)) == 1:
        return mean_val, mean_val, mean_val

    import random
    rng = random.Random(seed)

    boot_means: List[float] = []
    for _ in range(num_samples):
        sample = [values[rng.randint(0, n - 1)] for _ in range(n)]
        boot_means.append(sum(sample) / float(n))

    boot_means.sort()
    alpha = (1.0 - confidence_level) / 2.0
    lower_idx = int(math.floor(alpha * num_samples))
    upper_idx = int(math.ceil((1.0 - alpha) * num_samples)) - 1
    lower_idx = max(0, min(lower_idx, num_samples - 1))
    upper_idx = max(0, min(upper_idx, num_samples - 1))

    return mean_val, float(boot_means[lower_idx]), float(boot_means[upper_idx])


# =============================================================================
# Evaluation Engine & Protocol
# =============================================================================

METRIC_NAMES = ["P@5", "P@10", "R@10", "F1@10", "MRR", "nDCG@10"]


def evaluate_query(
    ranked_doc_ids: List[str],
    relevance_grades: Dict[str, float],
) -> Dict[str, float]:
    """Computes all standard retrieval metrics for a single query."""
    relevant_set = {doc_id for doc_id, grade in relevance_grades.items() if grade > 0}
    return {
        "P@5": precision_at_k(ranked_doc_ids, relevant_set, k=5),
        "P@10": precision_at_k(ranked_doc_ids, relevant_set, k=10),
        "R@10": recall_at_k(ranked_doc_ids, relevant_set, k=10),
        "F1@10": f1_at_k(ranked_doc_ids, relevant_set, k=10),
        "MRR": reciprocal_rank(ranked_doc_ids, relevant_set),
        "nDCG@10": ndcg_at_k(ranked_doc_ids, relevance_grades, k=10),
    }


def evaluate_system(
    system_name: str,
    query_rankings: Dict[str, List[str]],
    qrels: Dict[str, Dict[str, float]],
    bootstrap_samples: int = DEFAULT_BOOTSTRAP_ITERATIONS,
    seed: int = DEFAULT_BOOTSTRAP_SEED,
) -> Dict[str, Any]:
    """Evaluates a single retrieval system across all test queries in qrels."""
    per_query_results: Dict[str, Dict[str, float]] = {}
    metric_values: Dict[str, List[float]] = {m: [] for m in METRIC_NAMES}

    for query_id, rel_grades in qrels.items():
        ranking = query_rankings.get(query_id, [])
        q_metrics = evaluate_query(ranking, rel_grades)
        per_query_results[query_id] = q_metrics
        for m in METRIC_NAMES:
            metric_values[m].append(q_metrics[m])

    aggregates: Dict[str, Dict[str, float]] = {}
    for m in METRIC_NAMES:
        mean, ci_low, ci_high = bootstrap_ci(
            metric_values[m],
            confidence_level=0.95,
            num_samples=bootstrap_samples,
            seed=seed,
        )
        aggregates[m] = {
            "mean": round(mean, 4),
            "ci_lower": round(ci_low, 4),
            "ci_upper": round(ci_high, 4),
        }

    return {
        "system": system_name,
        "query_count": len(qrels),
        "aggregates": aggregates,
        "per_query": per_query_results,
    }


# =============================================================================
# LaTeX & CSV Exporters
# =============================================================================

def generate_main_latex_table(results: List[Dict[str, Any]]) -> str:
    """Generates the main LaTeX table matching exact specified format."""
    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\renewcommand{\arraystretch}{1.4}",
        r"\setlength{\tabcolsep}{5pt}",
        r"\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}X r r r r r r@{}}",
        r"\toprule",
        r"\textbf{System} & \textbf{P@5} & \textbf{P@10} & \textbf{R@10} & \textbf{F1@10} & \textbf{MRR} & \textbf{nDCG@10} \\",
        r"\midrule",
    ]

    baselines = [r for r in results if r["system"] != "Proposed"]
    proposed = [r for r in results if r["system"] == "Proposed"]

    for r in baselines:
        sys_name = r["system"]
        aggs = r["aggregates"]
        vals = [f"{aggs[m]['mean']:.4f}" for m in METRIC_NAMES]
        lines.append(f"{sys_name} & " + " & ".join(vals) + r" \\")

    if proposed:
        lines.append(r"\midrule")
        for r in proposed:
            aggs = r["aggregates"]
            vals = [f"\\textbf{{{aggs[m]['mean']:.4f}}}" for m in METRIC_NAMES]
            lines.append(r"\textbf{Proposed} & " + " & ".join(vals) + r" \\")

    lines.extend([
        r"\bottomrule",
        r"\end{tabularx}",
        r"\caption{Retrieval results on the test set, with 95\% bootstrap confidence intervals in the supplementary material}",
        r"\label{tab:retrieval}",
        r"\end{table}",
    ])
    return "\n".join(lines)


def generate_supplementary_latex_table(results: List[Dict[str, Any]]) -> str:
    """Generates supplementary LaTeX table with 95% bootstrap confidence intervals."""
    lines = [
        r"\begin{table}[!htbp]",
        r"\centering",
        r"\small",
        r"\renewcommand{\arraystretch}{1.2}",
        r"\begin{tabular}{llrrr}",
        r"\toprule",
        r"\textbf{System} & \textbf{Metric} & \textbf{Mean} & \textbf{95\% CI Lower} & \textbf{95\% CI Upper} \\",
        r"\midrule",
    ]

    for sys_idx, r in enumerate(results):
        sys_name = r["system"]
        aggs = r["aggregates"]
        for m_idx, m in enumerate(METRIC_NAMES):
            s_mean = aggs[m]["mean"]
            s_low = aggs[m]["ci_lower"]
            s_high = aggs[m]["ci_upper"]
            label = sys_name if m_idx == 0 else ""
            lines.append(f"{label} & {m} & {s_mean:.4f} & {s_low:.4f} & {s_high:.4f} \\\\")
        if sys_idx < len(results) - 1:
            lines.append(r"\midrule")

    lines.extend([
        r"\bottomrule",
        r"\end{tabular}",
        r"\caption{Supplementary material: 95\% bootstrap confidence intervals (resampling $B=1000$ iterations with seed 42)}",
        r"\label{tab:retrieval_ci}",
        r"\end{table}",
    ])
    return "\n".join(lines)


def export_aggregate_csv(results: List[Dict[str, Any]], filepath: Union[str, Path]) -> None:
    """Exports aggregate system metrics and 95% CI bounds to CSV."""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    headers = [
        "System",
        "P@5", "P@5_ci_lower", "P@5_ci_upper",
        "P@10", "P@10_ci_lower", "P@10_ci_upper",
        "R@10", "R@10_ci_lower", "R@10_ci_upper",
        "F1@10", "F1@10_ci_lower", "F1@10_ci_upper",
        "MRR", "MRR_ci_lower", "MRR_ci_upper",
        "nDCG@10", "nDCG@10_ci_lower", "nDCG@10_ci_upper",
    ]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for r in results:
            row = [r["system"]]
            for m in METRIC_NAMES:
                row.extend([
                    r["aggregates"][m]["mean"],
                    r["aggregates"][m]["ci_lower"],
                    r["aggregates"][m]["ci_upper"],
                ])
            writer.writerow(row)


def export_detailed_json(
    results: List[Dict[str, Any]],
    qrels: Dict[str, Dict[str, float]],
    rankings: Dict[str, Dict[str, List[str]]],
    filepath: Union[str, Path],
    metadata: Optional[Dict[str, Any]] = None,
) -> None:
    """Exports comprehensive JSON with metadata, qrels, per-query rankings, and confidence intervals."""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "metadata": metadata or {},
        "evaluation_protocol": {
            "metrics": METRIC_NAMES,
            "bootstrap_confidence_level": 0.95,
            "bootstrap_seed": DEFAULT_BOOTSTRAP_SEED,
            "bootstrap_iterations": DEFAULT_BOOTSTRAP_ITERATIONS,
            "top_k_evaluation": 10,
        },
        "qrels_summary": {
            "total_queries": len(qrels),
            "total_relevance_judgments": sum(len(v) for v in qrels.values()),
        },
        "rankings": rankings,
        "systems": results,
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


# =============================================================================
# Qrels / Ground-Truth Validation Protocol
# =============================================================================

class ScientificEvaluationProtocolError(RuntimeError):
    """Raised when ground-truth relevance annotations are missing or scientifically invalid."""
    pass


def load_ground_truth_qrels(qrels_path: Optional[Union[str, Path]] = None) -> Dict[str, Dict[str, float]]:
    """Loads query-passage ground-truth relevance annotations (qrels)."""
    if qrels_path is None:
        raise ScientificEvaluationProtocolError(
            "CRITICAL: No ground-truth relevance annotations (qrels) path provided. "
            "Under rigorous scientific evaluation requirements, IR metrics (P@k, R@k, F1@k, MRR, nDCG@k) "
            "CANNOT be computed without verified relevance judgments. "
            "Never invent relevance labels or fabricate metric values."
        )

    path = Path(qrels_path)
    if not path.exists():
        raise ScientificEvaluationProtocolError(
            f"CRITICAL: Ground-truth relevance annotations file '{path}' does not exist. "
            "Evaluation cannot proceed until an authoritative qrels file is supplied."
        )

    qrels: Dict[str, Dict[str, float]] = {}

    if path.suffix.lower() == ".json":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ScientificEvaluationProtocolError(f"Qrels JSON at '{path}' must be a mapping of query_id -> {dict}.")
        for qid, docs in data.items():
            if isinstance(docs, dict):
                qrels[str(qid)] = {str(did): float(g) for did, g in docs.items()}
            elif isinstance(docs, list):
                qrels[str(qid)] = {str(did): 1.0 for did in docs}
    elif path.suffix.lower() in [".csv", ".tsv", ".txt"]:
        sep = "\t" if path.suffix.lower() in [".tsv", ".txt"] else ","
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=sep)
            for row in reader:
                if not row or row[0].startswith("#"):
                    continue
                if len(row) >= 4:
                    qid, _, docid, rel = row[0].strip(), row[1].strip(), row[2].strip(), float(row[3].strip())
                    qrels.setdefault(qid, {})[docid] = rel
                elif len(row) >= 3:
                    qid, docid, rel = row[0].strip(), row[1].strip(), float(row[2].strip())
                    qrels.setdefault(qid, {})[docid] = rel
                elif len(row) == 2:
                    qid, docid = row[0].strip(), row[1].strip()
                    qrels.setdefault(qid, {})[docid] = 1.0

    if not qrels:
        raise ScientificEvaluationProtocolError(
            f"CRITICAL: Qrels file '{path}' contains 0 valid relevance judgments. "
            "Scientific evaluation is not possible without positive and negative relevance judgments."
        )

    return qrels


def inspect_repository_relevance_status() -> Dict[str, Any]:
    """Inspects the repository data assets to identify whether ground-truth relevance judgments exist."""
    base_dir = Path(__file__).resolve().parent.parent
    canonical_queries_path = base_dir / "data" / "processed" / "canonical_1000_queries.json"
    literature_tolkappiyam_path = base_dir / "data" / "literature_store" / "passages_tolkappiyam.json"

    queries_count = 0
    if canonical_queries_path.exists():
        with open(canonical_queries_path, "r", encoding="utf-8") as f:
            q_data = json.load(f)
            queries_count = len(q_data) if isinstance(q_data, list) else 0

    corpus_passages: List[str] = []
    if literature_tolkappiyam_path.exists():
        with open(literature_tolkappiyam_path, "r", encoding="utf-8") as f:
            p_data = json.load(f)
            if isinstance(p_data, list):
                corpus_passages = [p.get("id") for p in p_data if p.get("id")]

    known_candidates = [
        base_dir / "data" / "processed" / "qrels.json",
        base_dir / "data" / "processed" / "retrieval_ground_truth.json",
        base_dir / "evaluation" / "qrels.json",
    ]
    existing_qrels_file = None
    for cand in known_candidates:
        if cand.exists():
            existing_qrels_file = str(cand)
            break

    return {
        "canonical_queries_count": queries_count,
        "corpus_passages_count": len(corpus_passages),
        "corpus_passage_ids": corpus_passages,
        "existing_qrels_file": existing_qrels_file,
        "has_authoritative_qrels": existing_qrels_file is not None,
    }


# =============================================================================
# Execution Harness for the 5 Retrieval Systems
# =============================================================================

def run_retrieval_systems(
    test_queries: List[Dict[str, Any]],
    top_k: int = 10,
) -> Dict[str, Dict[str, List[str]]]:
    """
    Executes the 5 canonical retrieval systems on the exact same test queries, corpus,
    and top-k parameter:
    1. BM25 (BM25Retriever)
    2. Dense (VectorStore)
    3. Hybrid RRF (HybridRetriever)
    4. GraphRAG (GraphRetriever)
    5. Proposed (HybridRAGPipeline)
    """
    # Import retrieval engines safely
    base_dir = Path(__file__).resolve().parent.parent
    if str(base_dir) not in sys.path:
        sys.path.insert(0, str(base_dir))

    # Fast offline fallback for embeddings
    os.environ["TESTING_OFFLINE"] = "true"
    sys.modules["sentence_transformers"] = None

    from retrieval.bm25 import BM25Retriever
    from retrieval.vector_store import VectorStore
    from retrieval.graph_retriever import GraphRetriever
    from retrieval.hybrid_retriever import HybridRetriever
    from retrieval.hybrid_rag_pipeline import hybrid_rag_pipeline

    bm25 = BM25Retriever()
    dense = VectorStore()
    graph = GraphRetriever()
    hybrid = HybridRetriever()
    proposed = hybrid_rag_pipeline

    system_rankings: Dict[str, Dict[str, List[str]]] = {
        "BM25": {},
        "Dense": {},
        "Hybrid (RRF)": {},
        "GraphRAG": {},
        "Proposed": {},
    }

    for q_item in test_queries:
        qid = str(q_item.get("id"))
        q_text = q_item.get("query") or q_item.get("tamilQuery") or ""

        # 1. BM25
        bm25_res = bm25.search(q_text, top_k=top_k)
        bm25_ids = []
        for r, _ in bm25_res:
            doc_id = r.get("id") if isinstance(r, dict) else getattr(r, "passage_id", str(r))
            bm25_ids.append(doc_id)
        system_rankings["BM25"][qid] = bm25_ids

        # 2. Dense
        dense_res = dense.search(q_text, top_k=top_k)
        system_rankings["Dense"][qid] = [r.get("id") for r, _ in dense_res]

        # 3. Hybrid RRF
        hybrid_res = hybrid.search(q_text, top_k=top_k)
        system_rankings["Hybrid (RRF)"][qid] = [r.get("id") for r, _ in hybrid_res]

        # 4. GraphRAG
        graph_res = graph.search(q_text, top_k=top_k)
        system_rankings["GraphRAG"][qid] = [r.get("id") for r, _ in graph_res]

        # 5. Proposed Pipeline
        proposed_res = proposed.retrieve(q_text, top_k=top_k)
        system_rankings["Proposed"][qid] = [ev.passage_id for ev in proposed_res.items]

    return system_rankings


def execute_evaluation(
    qrels_path: str,
    output_dir: str = "backend/evaluation/results",
    seed: int = DEFAULT_BOOTSTRAP_SEED,
    bootstrap_samples: int = DEFAULT_BOOTSTRAP_ITERATIONS,
    top_k: int = 10,
) -> int:
    """Executes full evaluation on verified qrels and exports all required formats."""
    qrels = load_ground_truth_qrels(qrels_path)

    base_dir = Path(__file__).resolve().parent.parent
    canonical_queries_path = base_dir / "data" / "processed" / "canonical_1000_queries.json"
    with open(canonical_queries_path, "r", encoding="utf-8") as f:
        all_queries = json.load(f)

    query_lookup = {str(q.get("id")): q for q in all_queries}
    test_queries = []
    for qid in qrels:
        if qid in query_lookup:
            test_queries.append(query_lookup[qid])
        else:
            test_queries.append({"id": qid, "query": qid})

    print(f"Running retrieval on {len(test_queries)} queries across 5 systems...")
    system_rankings = run_retrieval_systems(test_queries, top_k=top_k)

    results: List[Dict[str, Any]] = []
    for sys_name in ["BM25", "Dense", "Hybrid (RRF)", "GraphRAG", "Proposed"]:
        sys_eval = evaluate_system(
            system_name=sys_name,
            query_rankings=system_rankings[sys_name],
            qrels=qrels,
            bootstrap_samples=bootstrap_samples,
            seed=seed,
        )
        results.append(sys_eval)

    # Export formats
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / "retrieval_evaluation_results.json"
    csv_path = out_dir / "retrieval_evaluation_summary.csv"
    tex_main_path = out_dir / "retrieval_table.tex"
    tex_supp_path = out_dir / "retrieval_table_ci.tex"

    export_detailed_json(results, qrels, system_rankings, json_path)
    export_aggregate_csv(results, csv_path)

    tex_main = generate_main_latex_table(results)
    with open(tex_main_path, "w", encoding="utf-8") as f:
        f.write(tex_main)

    tex_supp = generate_supplementary_latex_table(results)
    with open(tex_supp_path, "w", encoding="utf-8") as f:
        f.write(tex_supp)

    print("\n=== Evaluation Complete ===")
    print(f"Generated JSON: {json_path}")
    print(f"Generated CSV:  {csv_path}")
    print(f"Main LaTeX:     {tex_main_path}")
    print(f"Supp LaTeX:     {tex_supp_path}")
    print("\n--- Main LaTeX Table ---")
    print(tex_main)
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Rigorous Retrieval Evaluation Suite for Classical Tamil Literature Reasoner"
    )
    parser.add_argument(
        "--qrels",
        type=str,
        default=None,
        help="Path to authoritative ground-truth relevance annotations file (JSON or TREC format).",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="backend/evaluation/results",
        help="Directory where output JSON, CSV, and LaTeX tables will be saved.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_BOOTSTRAP_SEED,
        help="Random seed for 95% bootstrap confidence intervals (default: 42).",
    )
    parser.add_argument(
        "--bootstrap-samples",
        type=int,
        default=DEFAULT_BOOTSTRAP_ITERATIONS,
        help="Number of bootstrap resampling iterations (default: 1000).",
    )
    parser.add_argument(
        "--check-status",
        action="store_true",
        help="Inspect repository ground-truth relevance status without running evaluation.",
    )

    args = parser.parse_args()
    status = inspect_repository_relevance_status()

    if args.check_status:
        print("=== Repository Retrieval Evaluation Status ===")
        print(f"Canonical queries count: {status['canonical_queries_count']}")
        print(f"Corpus passages count:   {status['corpus_passages_count']}")
        print(f"Passage IDs:             {status['corpus_passage_ids']}")
        print(f"Authoritative Qrels:     {status['has_authoritative_qrels']} ({status['existing_qrels_file']})")
        return 0

    if not args.qrels and not status["has_authoritative_qrels"]:
        error_msg = (
            "\n" + "=" * 80 + "\n"
            "SCIENTIFIC EVALUATION PROTOCOL ERROR: GROUND-TRUTH RELEVANCE LABELS MISSING\n"
            "=" * 80 + "\n"
            "Rigorous IR evaluation requires verified ground-truth relevance judgments (qrels)\n"
            "mapping test queries to relevant corpus passages.\n\n"
            f"1. Query Corpus: {status['canonical_queries_count']} queries in backend/data/processed/canonical_1000_queries.json\n"
            f"2. Active Corpus: {status['corpus_passages_count']} passages in backend/data/literature_store/passages_tolkappiyam.json:\n"
            f"   {status['corpus_passage_ids']}\n"
            "3. Ground-truth relevance judgments (qrels): MISSING from repository.\n\n"
            "Per the strict scientific evaluation protocol:\n"
            "- IR metrics (P@5, P@10, R@10, F1@10, MRR, nDCG@10) CANNOT be fabricated or invented.\n"
            "- Retrieval similarity or latency cannot be substituted for relevance-based IR metrics.\n"
            "- Evaluation is NOT scientifically valid until authoritative labels are supplied.\n\n"
            "REQUIRED ACTION:\n"
            "Supply an authoritative relevance annotation file using:\n"
            "  python backend/evaluation/retrieval_evaluation.py --qrels <path_to_qrels.json>\n"
            "Expected Qrels Format (JSON):\n"
            "  {\n"
            '    "Q-0073": {"tol-porul-akam-004": 1.0, "tol-porul-akam-005": 1.0},\n'
            '    "Q-0074": {"tol-porul-akam-005": 1.0}\n'
            "  }\n"
            "=" * 80
        )
        print(error_msg, file=sys.stderr)
        return 1

    qrels_file = args.qrels or status["existing_qrels_file"]
    return execute_evaluation(
        qrels_path=qrels_file,
        output_dir=args.output_dir,
        seed=args.seed,
        bootstrap_samples=args.bootstrap_samples,
    )


if __name__ == "__main__":
    sys.exit(main())
