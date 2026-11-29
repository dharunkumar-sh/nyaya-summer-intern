"""Warm Flask blueprint benchmark. Run from backend with PYTHONPATH set to backend."""
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor

from flask import Flask
from routes.v1.corpus_routes import v1_corpus_bp

app = Flask(__name__)
app.register_blueprint(v1_corpus_bp, url_prefix="/api/v1/corpus")
path = "/api/v1/corpus/iyals"


def request_once(_):
    with app.test_client() as client:
        start = time.perf_counter()
        response = client.get(path)
        return (time.perf_counter() - start) * 1000, response.status_code


if __name__ == "__main__":
    with app.test_client() as client:
        response = client.get(path)
        assert response.status_code == 200
        print("Data SHA256", hashlib.sha256(str(response.json["data"]).encode()).hexdigest())
    print("threads p50_ms p95_ms p99_ms requests_per_sec errors cpu_pct")
    for workers in (1, 8, 32):
        start = time.perf_counter()
        cpu = time.process_time()
        with ThreadPoolExecutor(workers) as pool:
            results = list(pool.map(request_once, range(512)))
        elapsed = time.perf_counter() - start
        times = sorted(duration for duration, _ in results)
        print(workers, *(round(times[i], 3) for i in (255, 486, 506)),
              round(512 / elapsed, 1), sum(status != 200 for _, status in results),
              round(100 * (time.process_time() - cpu) / elapsed, 1))
