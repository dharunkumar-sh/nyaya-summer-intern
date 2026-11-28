"""
Unit tests for retrieval evaluation metrics and bootstrap confidence intervals.
Evaluates Precision@k, Recall@k, F1@k, MRR, nDCG@k, and bootstrap calculations on known toy rankings.
"""
import math
import pytest
from evaluation.retrieval_evaluation import (
    precision_at_k,
    recall_at_k,
    f1_at_k,
    reciprocal_rank,
    dcg_at_k,
    ndcg_at_k,
    bootstrap_ci,
    evaluate_query,
    evaluate_system,
)


def test_precision_at_k():
    ranked = ["d1", "d2", "d3", "d4", "d5"]
    relevant = {"d1", "d3"}

    # P@1 = 1 / 1 = 1.0
    assert precision_at_k(ranked, relevant, k=1) == pytest.approx(1.0)
    # P@2 = 1 / 2 = 0.5
    assert precision_at_k(ranked, relevant, k=2) == pytest.approx(0.5)
    # P@3 = 2 / 3 = 0.6667
    assert precision_at_k(ranked, relevant, k=3) == pytest.approx(2.0 / 3.0)
    # P@5 = 2 / 5 = 0.4
    assert precision_at_k(ranked, relevant, k=5) == pytest.approx(0.4)
    # P@10 = 2 / 10 = 0.2
    assert precision_at_k(ranked, relevant, k=10) == pytest.approx(0.2)

    # Empty inputs
    assert precision_at_k([], relevant, k=5) == 0.0
    assert precision_at_k(ranked, set(), k=5) == 0.0


def test_recall_at_k():
    ranked = ["d1", "d2", "d3", "d4", "d5"]
    relevant = {"d1", "d3", "d6"}  # total 3 relevant

    # R@1 = 1 / 3
    assert recall_at_k(ranked, relevant, k=1) == pytest.approx(1.0 / 3.0)
    # R@2 = 1 / 3
    assert recall_at_k(ranked, relevant, k=2) == pytest.approx(1.0 / 3.0)
    # R@3 = 2 / 3
    assert recall_at_k(ranked, relevant, k=3) == pytest.approx(2.0 / 3.0)
    # R@5 = 2 / 3
    assert recall_at_k(ranked, relevant, k=5) == pytest.approx(2.0 / 3.0)

    # Empty inputs
    assert recall_at_k([], relevant, k=5) == 0.0
    assert recall_at_k(ranked, set(), k=5) == 0.0


def test_f1_at_k():
    ranked = ["d1", "d2", "d3", "d4", "d5"]
    relevant = {"d1", "d3"}  # 2 relevant total

    # At k=5: P@5 = 2/5 = 0.4, R@5 = 2/2 = 1.0
    # Harmonic mean = 2 * (0.4 * 1.0) / (0.4 + 1.0) = 0.8 / 1.4 = 4/7 approx 0.5714
    assert f1_at_k(ranked, relevant, k=5) == pytest.approx(4.0 / 7.0)

    # Zero overlap
    assert f1_at_k(["d4", "d5"], relevant, k=2) == 0.0


def test_reciprocal_rank():
    # Relevant item at rank 1
    assert reciprocal_rank(["d1", "d2", "d3"], {"d1"}) == pytest.approx(1.0)
    # Relevant item at rank 2
    assert reciprocal_rank(["d2", "d1", "d3"], {"d1"}) == pytest.approx(0.5)
    # Relevant item at rank 3
    assert reciprocal_rank(["d2", "d3", "d1"], {"d1"}) == pytest.approx(1.0 / 3.0)
    # No relevant item
    assert reciprocal_rank(["d2", "d3", "d4"], {"d1"}) == 0.0
    assert reciprocal_rank([], {"d1"}) == 0.0


def test_dcg_and_ndcg_at_k():
    # Binary relevance: d1 (rel=1), d2 (rel=0), d3 (rel=1)
    relevance = {"d1": 1.0, "d3": 1.0}
    ranked = ["d1", "d2", "d3"]

    # DCG@3:
    # rank 1 (d1): (2^1 - 1) / log2(2) = 1.0 / 1.0 = 1.0
    # rank 2 (d2): 0.0
    # rank 3 (d3): (2^1 - 1) / log2(4) = 1.0 / 2.0 = 0.5
    # Total DCG@3 = 1.5
    assert dcg_at_k(ranked, relevance, k=3) == pytest.approx(1.5)

    # Ideal ranking: ["d1", "d3", "d2"]
    # IDCG@3:
    # rank 1: 1.0 / log2(2) = 1.0
    # rank 2: 1.0 / log2(3) = 1.0 / 1.5849625 = 0.63092975
    # Total IDCG@3 = 1.63092975
    expected_idcg = 1.0 + 1.0 / math.log2(3)
    assert ndcg_at_k(ranked, relevance, k=3) == pytest.approx(1.5 / expected_idcg)

    # Perfect ranking should yield nDCG = 1.0
    assert ndcg_at_k(["d1", "d3", "d2"], relevance, k=3) == pytest.approx(1.0)

    # Empty cases
    assert ndcg_at_k([], relevance, k=3) == 0.0
    assert ndcg_at_k(ranked, {}, k=3) == 0.0


def test_bootstrap_ci():
    # Constant values -> CI bounds should equal mean
    values = [0.8, 0.8, 0.8, 0.8, 0.8]
    mean, ci_low, ci_high = bootstrap_ci(values, confidence_level=0.95, seed=42)
    assert mean == pytest.approx(0.8)
    assert ci_low == pytest.approx(0.8)
    assert ci_high == pytest.approx(0.8)

    # Variable values
    var_values = [0.1, 0.5, 0.9, 0.2, 0.8, 0.4, 0.6, 0.7]
    mean_var, low_var, high_var = bootstrap_ci(var_values, confidence_level=0.95, num_samples=1000, seed=42)
    assert mean_var == pytest.approx(sum(var_values) / len(var_values))
    assert low_var <= mean_var <= high_var
    assert low_var >= min(var_values)
    assert high_var <= max(var_values)


def test_evaluate_query():
    ranked = ["p1", "p2", "p3"]
    qrel = {"p1": 1.0, "p3": 1.0}
    res = evaluate_query(ranked, qrel)

    assert "P@5" in res
    assert "P@10" in res
    assert "R@10" in res
    assert "F1@10" in res
    assert "MRR" in res
    assert "nDCG@10" in res
    assert res["MRR"] == 1.0
    assert res["P@5"] == pytest.approx(2.0 / 5.0)
    assert res["R@10"] == pytest.approx(1.0)

