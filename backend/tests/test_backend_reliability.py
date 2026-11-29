from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from time import sleep
from unittest.mock import Mock

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as backend_app
from services.corpus_service import get_corpus_service
from services.neo4j_service import Neo4jService
from retrieval.embeddings import SentenceTransformerEmbeddingGenerator


def test_driver_created_once_on_concurrent_first_use(monkeypatch):
    service = Neo4jService(uri="bolt://localhost", username="test", password="test")
    driver = Mock()
    def create():
        sleep(0.01)
        return driver
    factory = Mock(side_effect=create)
    monkeypatch.setattr(service, "_create_driver", factory)
    barrier = Barrier(8)
    def acquire(_):
        barrier.wait(timeout=5)
        return service.get_driver()
    with ThreadPoolExecutor(8) as pool:
        assert all(item is driver for item in pool.map(acquire, range(8)))
    factory.assert_called_once()
    service.close()
    service.close()
    driver.close.assert_called_once()


def test_shared_model_preserves_independent_fallback(monkeypatch):
    model = Mock()
    def load(generator):
        generator._st_model = model
    monkeypatch.setattr(SentenceTransformerEmbeddingGenerator, "_models", {})
    monkeypatch.setattr(SentenceTransformerEmbeddingGenerator, "_init_model", load)
    monkeypatch.delenv("TESTING_OFFLINE", raising=False)
    first = SentenceTransformerEmbeddingGenerator()
    second = SentenceTransformerEmbeddingGenerator()
    assert first._st_model is second._st_model is model
    assert first._encode_lock is second._encode_lock
    assert first._fallback_encoder is not second._fallback_encoder


def test_iyal_counts_match_original_scan():
    service = get_corpus_service()
    for iyal in service.get_iyals():
        assert iyal.sutra_count == sum(s.iyal.lower() == iyal.name.lower() for s in service._sutras)


def test_cache_clear_error_response(monkeypatch):
    from retrieval.rag_service import rag_engine
    monkeypatch.setattr(rag_engine, "clear_runtime_cache", Mock(side_effect=RuntimeError("internal detail")))
    response = backend_app.create_app("testing").test_client().post("/api/system/clear-cache")
    assert response.status_code == 500
    assert response.json["success"] is False
    assert b"internal detail" not in response.data



def test_invalid_pagination_returns_validation_error():
    response = backend_app.create_app("testing").test_client().get("/api/v1/corpus/sutras?page=abc")
    assert response.status_code == 422


def test_readiness_with_empty_index(monkeypatch):
    from retrieval.rag_service import rag_engine
    client = backend_app.create_app("testing").test_client()
    assert client.get("/api/system/ready").status_code == 200
    monkeypatch.setattr(rag_engine, "chunks", [])
    assert client.get("/api/system/ready").status_code == 503
    assert client.get("/api/system/ping").status_code == 200


def test_openrouter_stops_when_retry_budget_expires(monkeypatch):
    from importlib import import_module
    module = import_module("llm.openrouter_client")
    client = module.OpenRouterClient(api_key="test", timeout=2, fallback_models=["second"])
    monkeypatch.setattr(client, "_build_prompt_messages", Mock(return_value=[]))
    monkeypatch.setattr(module, "monotonic", Mock(side_effect=[10, 10, 13]))
    post = Mock(return_value=Mock(status_code=400, text="response_format"))
    monkeypatch.setattr(client._session(), "post", post)
    fallback = Mock(return_value=object())
    monkeypatch.setattr(client, "_fallback_deterministic_synthesis", fallback)
    assert client.synthesize_grounded_answer("test", None, lang_info={}) is fallback.return_value
    post.assert_called_once()
    assert post.call_args.kwargs["timeout"] == 2


def test_operator_token_guards_registered_maintenance_endpoints(monkeypatch):
    from api.operator_auth import OPERATOR_ENDPOINTS
    monkeypatch.setenv("OPERATOR_API_TOKEN", "unit-test-token")
    app = backend_app.create_app("testing")
    client = app.test_client()
    assert OPERATOR_ENDPOINTS <= set(app.view_functions)
    for rule in app.url_map.iter_rules():
        if rule.endpoint in OPERATOR_ENDPOINTS:
            assert client.post(rule.rule).status_code == 401
    assert client.post("/api/system/clear-cache", headers={
        "Authorization": "Bearer unit-test-token"
    }).status_code == 200
    assert client.get("/api/system/ping").status_code == 200


def test_connectivity_cache_scopes_results_and_deduplicates(monkeypatch):
    service = Neo4jService()
    def probe(database):
        sleep(0.01)
        return {"database": database, "connected": True}
    probe_mock = Mock(side_effect=probe)
    monkeypatch.setattr(service, "_probe_database", probe_mock)
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(service.verify_connectivity, ["first"] * 8))
    probe_mock.assert_called_once_with("first")
    results[0]["connected"] = False
    assert service.verify_connectivity("first")["connected"]
    assert service.verify_connectivity("second")["database"] == "second"
    service.clear_cache()
    service.verify_connectivity("second")
    assert probe_mock.call_count == 3


def test_graph_cache_respects_limits_and_inflight_invalidation(monkeypatch):
    from threading import Event
    from retrieval.graph_hybrid_search import GraphHybridSearchService, kg_instance
    service = GraphHybridSearchService()
    monkeypatch.setattr(kg_instance.store, "has_node", lambda _: True)
    started, resume = Event(), Event()
    def load(*args):
        started.set()
        assert resume.wait(3)
        return object()
    reader = Mock(side_effect=load)
    monkeypatch.setattr(service, "_retrieve_from_in_memory", reader)
    with ThreadPoolExecutor(1) as pool:
        pending = pool.submit(service.retrieve_passage_graph_context, "p")
        assert started.wait(3)
        service.clear_cache()
        resume.set()
        stale = pending.result()
    current = service.retrieve_passage_graph_context("p")
    assert current is not stale
    assert service.retrieve_passage_graph_context("p") is current
    assert service.retrieve_passage_graph_context("p", max_nodes_per_passage=1) is not current
    assert reader.call_count == 3


def test_vector_cache_coalesces_identical_queries_and_can_be_flushed(monkeypatch):
    import numpy as np
    model = Mock()
    model.encode.return_value = np.array([[1.0, 0.0]], dtype=np.float32)
    monkeypatch.setattr(SentenceTransformerEmbeddingGenerator, "_models", {})
    monkeypatch.setattr(SentenceTransformerEmbeddingGenerator, "_init_model",
                        lambda generator: setattr(generator, "_st_model", model))
    monkeypatch.delenv("TESTING_OFFLINE", raising=False)
    encoder = SentenceTransformerEmbeddingGenerator()
    with ThreadPoolExecutor(8) as pool:
        vectors = list(pool.map(encoder.encode_one, ["example"] * 16))
    model.encode.assert_called_once()
    vectors[0][0] = 0
    assert encoder.encode_one("example")[0] == 1
    encoder.clear_query_vectors()
    encoder.encode_one("example")
    assert model.encode.call_count == 2


def test_provider_backoff_skips_unavailable_model(monkeypatch):
    from importlib import import_module
    module = import_module("llm.openrouter_client")
    client = module.OpenRouterClient(api_key="test", model="primary", fallback_models=[])
    clock = [100.0]
    monkeypatch.setattr(module, "monotonic", lambda: clock[0])
    monkeypatch.setattr(client, "_build_prompt_messages", Mock(return_value=[]))
    monkeypatch.setattr(client, "_fallback_deterministic_synthesis", Mock(return_value=None))
    post = Mock(return_value=Mock(status_code=503))
    monkeypatch.setattr(client._session(), "post", post)
    for _ in range(2):
        client.synthesize_grounded_answer("test", None, lang_info={})
    assert post.call_count == 1
    clock[0] += 1.1
    client.synthesize_grounded_answer("test", None, lang_info={})
    assert post.call_count == 2


def test_rebuild_keeps_serving_previous_snapshot_on_failure(monkeypatch):
    from importlib import import_module
    import pytest
    module = import_module("retrieval.rag_service")
    original = module.rag_engine._get_current_object()
    candidate = Mock()
    candidate.index_corpus.side_effect = RuntimeError("index unavailable")
    monkeypatch.setattr(module, "RAGRetrievalEngine", Mock(return_value=candidate))
    with pytest.raises(RuntimeError):
        module.rebuild_corpus_index()
    assert module.rag_engine._get_current_object() is original
    assert module._pending_rebuild is None


def test_rebuild_publishes_only_completed_snapshot(monkeypatch):
    from importlib import import_module
    from threading import Event
    module = import_module("retrieval.rag_service")
    original = module.rag_engine._get_current_object()
    monkeypatch.setattr(module, "_active_engine", original)
    candidate = Mock()
    entered, resume = Event(), Event()
    def index():
        entered.set()
        assert resume.wait(5)
        return {"status": "ready"}
    candidate.index_corpus.side_effect = index
    factory = Mock(return_value=candidate)
    monkeypatch.setattr(module, "RAGRetrievalEngine", factory)
    with ThreadPoolExecutor(2) as pool:
        owner = pool.submit(module.rebuild_corpus_index)
        assert entered.wait(5)
        assert module.rag_engine._get_current_object() is original
        waiting = Event()
        future = module._pending_rebuild
        original_result = future.result
        def wait():
            waiting.set()
            return original_result()
        monkeypatch.setattr(future, "result", wait)
        follower = pool.submit(module.rebuild_corpus_index)
        assert waiting.wait(5)
        resume.set()
        assert owner.result() == follower.result() == {"status": "ready"}
    factory.assert_called_once()
    assert module.rag_engine._get_current_object() is candidate


def test_distinct_queries_share_one_inference_batch():
    from threading import Lock
    import numpy as np
    from retrieval.embeddings import _QueryVectorCache

    gate = Barrier(4)
    lock = Lock()
    class InferenceLock:
        def __enter__(self):
            gate.wait(timeout=5)
            lock.acquire()

        def __exit__(self, *_):
            lock.release()

    model = Mock()
    model.encode.side_effect = lambda texts, **_: np.array([[int(text)] for text in texts])
    cache = _QueryVectorCache()
    inference_lock = InferenceLock()
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda i: cache.encode(str(i), model, inference_lock), range(4)))
    assert [vector.item() for vector in results] == list(range(4))
    model.encode.assert_called_once()
