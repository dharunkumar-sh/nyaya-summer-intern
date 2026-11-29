"""Optional server-to-server authorization for graph changes and index maintenance."""
from hmac import compare_digest

from flask import Flask, request

from api.responses import error_response


OPERATOR_ENDPOINTS = frozenset({
    "corpus.preprocess_corpus",
    "kg.sync_to_neo4j",
    "kg.mutate_kg",
    "kg.mutate_entity",
    "kg.mutate_relationship",
    "retrieval.trigger_indexing",
    "retrieval.clear_cache_endpoint",
    "search.rebuild_embeddings",
    "system.clear_system_cache",
})


def register_operator_auth(app: Flask) -> None:
    @app.before_request
    def authorize_operator():
        token = app.config.get("OPERATOR_API_TOKEN")
        if not token or request.method != "POST" or request.endpoint not in OPERATOR_ENDPOINTS:
            return None
        authorization = request.authorization
        candidate = authorization.token if authorization and authorization.type.lower() == "bearer" else None
        if candidate and compare_digest(candidate.encode(), token.encode()):
            return None
        response, status = error_response("Operator authorization required", "UNAUTHORIZED", status_code=401)
        response.headers["WWW-Authenticate"] = 'Bearer realm="backend-operations"'
        return response, status
