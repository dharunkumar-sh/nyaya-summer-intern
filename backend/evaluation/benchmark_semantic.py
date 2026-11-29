"""Compare cold query misses and repeated queries with the local transformer."""
import os
import time
from concurrent.futures import ThreadPoolExecutor

os.environ.update(FLASK_ENV="testing", NEO4J_URI="", NEO4J_PASSWORD="",
                  OPENROUTER_API_KEY="", HF_HUB_OFFLINE="1")
from app import app

QUERIES = ("grammar", "love", "landscape", "poetry")


def search(query):
    with app.test_client() as client:
        start = time.perf_counter()
        response = client.post("/api/retrieval/semantic", json={"query": query, "top_k": 3})
        return (time.perf_counter() - start) * 1000, response.status_code


if __name__ == "__main__":
    for query in QUERIES:
        assert search(query)[1] == 200
    for distinct in (False, True):
        for workers in (1, 4):
            queries = [f"{QUERIES[i % 4]} {workers} {i}" if distinct else QUERIES[i % 4]
                       for i in range(32)]
            start = time.perf_counter()
            with ThreadPoolExecutor(workers) as pool:
                results = list(pool.map(search, queries))
            elapsed = time.perf_counter() - start
            times = sorted(t for t, _ in results)
            print("semantic_metrics", "unique" if distinct else "repeated", workers,
                  *(round(times[i], 2) for i in (15, 30, 31)), round(32 / elapsed, 2),
                  sum(status != 200 for _, status in results))
