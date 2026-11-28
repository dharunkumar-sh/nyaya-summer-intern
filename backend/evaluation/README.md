# Retrieval Evaluation Protocol & Benchmark Documentation

## 1. Overview & Evaluation Policy
This document outlines the rigorous Information Retrieval (IR) evaluation protocol for the Classical Tamil Neuro-Symbolic Reasoner repository.

Following academic standards and strict scientific reproducibility principles:
- **No Synthetic / Hallucinated Ground Truth**: IR evaluation metrics ($P@5$, $P@10$, $R@10$, $F1@10$, $\text{MRR}$, $\text{nDCG}@10$) are computed exclusively against authoritative human-annotated or verifiably grounded query-to-passage relevance judgments (qrels).
- **Prohibition of Metric Fabrication**: The evaluator explicitly refuses to compute or publish mock numeric evaluation tables when valid relevance judgments do not exist. Incomplete, synthetic, or ad-hoc labels are never substituted for authoritative annotations.
- **Strict Separation of IR Metrics from Operational Telemetry**: Latency, internal confidence heuristic scores, and dense cosine similarity are never substituted for relevance-based IR metrics.

---

## 2. Dataset and Corpus Identifiers

### Query Corpus
- **File**: `backend/data/processed/canonical_1000_queries.json`
- **Total Queries**: 1,000 canonical queries
- **Query Types**: Why/Justification, What/Fact, How/Process, Who/Entity
- **Domains Covered**: Grammar (314), Porul (4), Akam (280), Puram (165), Culture (101), Literature (89), Meta (37), Commentary (10)
- **Primary Identifiers**: `Q-0001` through `Q-1000`

### Active Literary Passage Corpus
- **Files**:
  - `backend/data/literature_store/passages_tolkappiyam.json`
  - `backend/data/processed/preprocessed_corpus.json`
- **Total Ingested Passages**: 6 canonical sūtras from *Tolkāppiyam* (*Poruḷatikāram*)
- **Canonical Passage Identifiers**:
  1. `tol-porul-akam-003`: Sūtra 3 (*Mutalporuḷ, Karupporuḷ, Uripporuḷ* tripartite semiotics)
  2. `tol-porul-akam-004`: Sūtra 4 (*Mutalporuḷ* dual spatial-temporal grounding)
  3. `tol-porul-akam-005`: Sūtra 5 (*Tiṇai* landscape deities and ecological distribution)
  4. `tol-porul-akam-014`: Sūtra 14 (*Uripporuḷ* affective moods: Puṇartal, Pirital, Iruttal, Iraṅkal, Ūṭal)
  5. `tol-porul-mey-001`: Sūtra 248 (*Meyppāṭṭiyal* eight aesthetic sentiments)
  6. `tol-porul-akam-018`: Sūtra 18 (*Karupporuḷ* biotic signifiers: deity, food, animals, flora, music)

---

## 3. Retrieval Systems Under Evaluation
All 5 retrieval systems are evaluated on the exact same test queries, active corpus, and top-$k$ ($k=10$) setting:

1. **BM25 Lexical Baseline** (`backend/retrieval/bm25.py`):
   - Tokenized keyword retrieval using `rank_bm25` (BM25Plus with $k_1=1.5, b=0.75, \delta=1.0$).
2. **Dense Vector Baseline** (`backend/retrieval/vector_store.py`):
   - Dense semantic vector retrieval with cosine similarity over 384-dimensional normalized embeddings.
3. **Hybrid RRF Baseline** (`backend/retrieval/hybrid_retriever.py`):
   - Reciprocal Rank Fusion ($k=60$) fusing BM25 lexical ranking, dense vector cosine ranking, and graph topological candidate rankings.
4. **GraphRAG Baseline** (`backend/retrieval/graph_retriever.py`):
   - Entity-driven Knowledge Graph traversal matching query entities and triples to canonical sūtra nodes.
5. **Proposed Pipeline** (`backend/retrieval/hybrid_rag_pipeline.py`):
   - Multi-channel neuro-symbolic retrieval combining Channel A (dense semantic vector), Channel B (BM25 keyword + exact entities), and Channel C (bounded graph traversal), followed by composite relevance fusion.

---

## 4. Formal Metric Definitions
For a query $q$, let $R_q$ denote the set of relevant passages ($|R_q| > 0$), and let $(d_1, d_2, \dots, d_k)$ denote the ordered list of retrieved passages returned by the system.

- **Precision at $k$ ($P@k$)**:
  $$P@k = \frac{\sum_{i=1}^k \mathbb{I}(d_i \in R_q)}{k}$$
  Evaluated at $k=5$ and $k=10$.

- **Recall at $k$ ($R@k$)**:
  $$R@k = \frac{\sum_{i=1}^k \mathbb{I}(d_i \in R_q)}{|R_q|}$$
  Evaluated at $k=10$.

- **F1 at $10$ ($F1@10$)**:
  Harmonic mean of $P@10$ and $R@10$:
  $$F1@10 = 2 \cdot \frac{P@10 \cdot R@10}{P@10 + R@10}$$
  (Defined as $0.0$ if $P@10 + R@10 = 0$).

- **Mean Reciprocal Rank (MRR)**:
  Reciprocal rank of the highest-ranked relevant item:
  $$\text{RR} = \begin{cases} \frac{1}{\min \{i \mid d_i \in R_q\}} & \text{if } \exists d_i \in R_q \\ 0 & \text{otherwise} \end{cases}$$
  $\text{MRR}$ is the average $\text{RR}$ across all evaluated test queries.

- **Normalized Discounted Cumulative Gain ($nDCG@10$)**:
  $$\text{DCG}@10 = \sum_{i=1}^{10} \frac{2^{\text{rel}_i} - 1}{\log_2(i + 1)}$$
  $$\text{nDCG}@10 = \frac{\text{DCG}@10}{\text{IDCG}@10}$$
  where $\text{IDCG}@10$ is the ideal $\text{DCG}$ obtained by sorting known relevant items descending by relevance grade.

---

## 5. Statistical Significance & Bootstrap Protocol
- **Method**: Non-parametric bootstrap resampling of queries with replacement.
- **Iterations ($B$)**: 1,000 resamples.
- **Confidence Level**: 95% two-tailed ($2.5\%$ lower percentile, $97.5\%$ upper percentile).
- **Random Seed**: Fixed at `42` (`DEFAULT_BOOTSTRAP_SEED = 42`) for deterministic reproducibility.

---

## 6. Execution Instructions

### Running the Evaluation Suite
```bash
# Check status of repository ground-truth relevance assets
python backend/evaluation/retrieval_evaluation.py --check-status

# Run full evaluation once authoritative qrels file is supplied
python backend/evaluation/retrieval_evaluation.py \
  --qrels <path_to_authoritative_qrels.json> \
  --output-dir backend/evaluation/results \
  --seed 42 \
  --bootstrap-samples 1000
```

### Running Metric Unit Tests
```bash
python -m pytest backend/tests/test_retrieval_evaluation.py -v
```

---

## 7. Current Ground-Truth Status & Scientific Limitations
- **Current Finding**: The repository currently lacks authoritative, human-annotated query-to-passage relevance judgments (qrels) mapping queries in `canonical_1000_queries.json` to passages in the active corpus.
- **Corpus Asymmetry**: While 1,000 canonical queries span Grammar, Poetics, Akam, and Puram across all of *Tolkāppiyam*, the currently ingested raw text corpus comprises 6 canonical sūtras.
- **Scientific Decision**: Under Requirements 4 & 5 of the specification, the evaluation script strictly refuses to report synthetic or fabricated numeric evaluation metrics for a journal submission until domain experts or annotators provide an authoritative relevance judgment mapping (`qrels.json`).

