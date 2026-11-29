"""Exercise read-only API routes over loopback HTTP using deterministic local services."""
import os
import time
from concurrent.futures import ThreadPoolExecutor
from threading import Thread, local

import requests
from werkzeug.serving import make_server, WSGIRequestHandler

os.environ.update(FLASK_ENV="testing", TESTING_OFFLINE="true", NEO4J_URI="", OPENROUTER_API_KEY="")
from app import app

PATHS = ("/api/system/ping", "/api/system/ready", "/api/corpus/info",
         "/api/v1/corpus/iyals", "/api/v1/corpus/sutras?page_size=2")
clients = local()


class QuietHandler(WSGIRequestHandler):
    def log_request(self, *args):
        pass


def fetch(base, index):
    if not hasattr(clients, "session"):
        clients.session = requests.Session()
    start = time.perf_counter()
    try:
        with clients.session.get(base + PATHS[index % len(PATHS)], timeout=10) as response:
            success = response.status_code == 200 and isinstance(response.json(), dict)
    except (requests.RequestException, ValueError):
        success = False
    return (time.perf_counter() - start) * 1000, success


if __name__ == "__main__":
    server = make_server("127.0.0.1", 0, app, threaded=True, request_handler=QuietHandler)
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        base = f"http://127.0.0.1:{server.server_port}"
        for index in range(len(PATHS)):
            assert fetch(base, index)[1], PATHS[index]
        for concurrency in (4, 32):
            start = time.perf_counter()
            with ThreadPoolExecutor(concurrency) as pool:
                results = list(pool.map(lambda index: fetch(base, index), range(500)))
            elapsed = time.perf_counter() - start
            times = sorted(duration for duration, _ in results)
            print("threads,p50,p95,p99,rps,errors", concurrency,
                  *(round(times[i], 2) for i in (249, 474, 494)),
                  round(len(results) / elapsed, 1), sum(not ok for _, ok in results))
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
