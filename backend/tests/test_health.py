import sys
from pathlib import Path

import pytest

# Make the backend directory importable.
BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

import app as backend_app


@pytest.fixture
def client(monkeypatch):
    # Mock corpus metadata so the test does not depend on real data.
    monkeypatch.setattr(
        backend_app.MetadataManager,
        "get_summary",
        lambda: {
            "corpus_name": "Tolkappiyam",
            "indexed_sutras_active": 100,
            "total_sutras_canonical": 100,
        },
    )

    # Mock Neo4j health so no live database is required.
    monkeypatch.setattr(
        backend_app.neo4j_service,
        "get_safe_connection_health",
        lambda: {
            "connected": True,
            "connection_status": "CONNECTED",
            "database_status": "ONLINE",
            "database": "neo4j",
            "message": "Mock database connection",
        },
    )

    app = backend_app.create_app("testing")
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_health_endpoint_returns_successful_response(client):
    response = client.get("/api/health")

    assert response.status_code == 200

    payload = response.get_json()
    assert isinstance(payload, dict)
    assert "data" in payload

    data = payload["data"]
    assert data["status"] == "HEALTHY"
    assert data["corpus"] == "Tolkappiyam"
    assert data["neo4j"]["connected"] is True