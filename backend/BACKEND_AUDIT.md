# Flask backend audit

Baseline commit `f455ff5`. Measurements used the repository's Windows virtual environment, six canonical sutras, 25 indexed chunks and the locally installed multilingual transformer. The corpus in the checkout is substantially smaller than the 1,610 canonical sutras reported as a metadata total.

## Architecture and changes

The Flask factory already registers feature blueprints and the v1 API, loads environment-specific configuration and installs centralized error handling. Domain services use corpus models, Pydantic schemas, NetworkX, local retrieval indexes and Neo4j repositories. The frontend consumes both legacy and v1 envelopes. Replacing these with one response schema or moving every module would add migration risk. The changes stay in the layers that own the affected behavior. The unused backend/config.py shadowed by the imported config package was removed, and the repository layout reference now points to the active package.

| Area | Finding and change |
|---|---|
| Retrieval initialization | Three generators loaded the same transformer at import. Each process now shares one successfully loaded instance per model name. Fitted fallback encoders remain corpus-specific. Explicit offline mode skips the heavyweight import. |
| Semantic lookup | Each model retains up to 256 exact query vectors, keyed by digest. Cache hits return independent arrays. Concurrent identical misses share work, and distinct waiting queries can use one batch. Indexing continues to use batch encoding. Explicit runtime-cache flushes clear the vectors. |
| Index rebuilds | The previous rebuild mutated the chunks, dense index, lexical index and lookup maps in sequence. A rebuild now prepares an independent engine and publishes it after successful indexing. Concurrent rebuild callers share one result. An exception or empty candidate leaves the serving index available. Rebuilds temporarily need space for both indexes. |
| Graph caching | Passage, depth, node limit and query now identify cached context. A 256-entry limit bounds retention. Graph mutation confirmation and sync invalidate the worker's cache. A read already in flight cannot repopulate a cleared generation. Local graph validation constructs the undirected graph once. |
| Corpus API | Chapter counts are built during corpus loading. A listing now performs one lookup per chapter. Concurrent initialization builds one corpus service. Invalid integer pagination inputs use the existing HTTP 422 validation envelope. |
| Neo4j | Concurrent first requests share one driver in the legacy service. Connectivity probes now share a five-second result scoped to the database and return independent dictionaries. One driver metadata operation supplies connectivity and server information. The v1 connection manager is still separate. |
| OpenRouter | A thread-local HTTP session reuses connections. Model fallbacks and response-format retries share a monotonic attempt budget. Transient HTTP and transport failures defer that model for 1–60 seconds with exponential backoff. Deterministic synthesis remains available. Requests' socket timeout does not impose a hard wall-clock deadline on a trickling response. |
| Operations | Local readiness is available at GET /api/system/ready. Liveness remains at GET /api/system/ping. The detailed system status and Neo4j probe are available independently. The cache-clear failure path now returns a JSON 500 and logs the exception. |
| Security | An optional server-side bearer token guards nine maintenance and mutation endpoints. Public docs CORS omits credential support. Provider error and generated-response previews were removed from two log messages. An advisory-scan workflow runs on production requirements changes or manual dispatch. |

## Measured performance

The paired corpus experiment loaded the baseline and changed backend in separate Python processes on the same machine. Each process warmed the v1 corpus blueprint and issued 512 requests at each concurrency. Latency starts at the test-client GET. Throughput includes client creation, thread scheduling and teardown. CPU is process CPU time divided by elapsed time and can exceed 100% with native threads. The response data SHA-256 matched on both revisions.

| Clients | p50 ms before / after | p95 ms before / after | p99 ms before / after | req/s before / after | CPU % before / after |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.634 / 0.676 | 1.082 / 1.069 | 1.461 / 1.404 | 1,284 / 1,181 | 98 / 303 |
| 8 | 0.698 / 0.529 | 1.685 / 1.134 | 127.574 / 64.415 | 1,207 / 1,524 | 103 / 98 |
| 32 | 0.711 / 0.429 | 1.067 / 0.852 | 1.613 / 1.048 | 1,100 / 1,674 | 104 / 107 |

All 3,072 measured corpus requests returned HTTP 200. Windows peak process working set fell from 2,936.8 to 1,470.9 MiB in the paired model-sharing experiment. Import plus all three workload runs took 37.94 and 25.51 seconds respectively. These figures were collected after introducing model sharing and before adding the bounded query-vector cache and index publication changes. They do not measure peak memory during a rebuild. The eight-client p99 spikes and single-client CPU reading warrant repeated isolated runs.

A separate local HTTP run exercised liveness, readiness, corpus metadata, chapters and paginated sutras through the full Flask application on a threaded Werkzeug server with offline retrieval. At four clients, 500 requests completed at 325 req/s with p50/p95/p99 of 11.87/17.43/20.70 ms. At 32 clients, another 500 completed at 400 req/s with 78.14/88.46/94.69 ms. Both runs had zero errors. A final repeat recorded 280 and 247 req/s at four and 32 clients with zero errors. Final p50/p95/p99 were 13.78/21.18/23.63 ms and 126.97/137.14/140.34 ms. The workload saturated on the final 32-client run. These measurements exclude WAN, production WSGI, provider latency, writes and a sustained soak.

### Semantic retrieval

Each cell shows baseline / final. This separate exercise used the real local transformer and the semantic POST route. Each scenario ran 32 requests after warmup. Repeated requests used four previously seen queries. Distinct queries had unique text. All requests returned HTTP 200. The sample is small enough that p99 is the slowest individual observation.

| Query mix | Clients | p50 ms | p95 ms | p99 ms | Requests/second |
|---|---:|---:|---:|---:|---:|
| Repeated | 1 | 21.64 / 1.26 | 47.98 / 2.77 | 51.15 / 2.98 | 38.40 / 555.75 |
| Repeated | 4 | 122.45 / 1.40 | 141.73 / 22.45 | 145.14 / 37.78 | 32.95 / 564.62 |
| Distinct | 1 | 25.17 / 36.46 | 56.05 / 47.25 | 62.10 / 53.94 | 33.50 / 26.85 |
| Distinct | 4 | 99.06 / 104.72 | 127.31 / 144.64 | 127.59 / 157.84 | 37.65 / 38.21 |

A first implementation serialized every miss and reached only 17.6 requests/second on four distinct concurrent queries. Batching waiting queries recovered that throughput. Single-client distinct-query throughput and four-client distinct-query tail latency remain regressions in the measured sample. The benchmark machine had other activity during this work. Repeat with production hardware, representative text lengths and isolated CPU capacity before setting an SLO.

## Regression and contract checks

The original suite passed all eight tests before edits. The expanded suite passed 23 tests in both local-transformer and offline modes. Coverage includes simultaneous Neo4j initialization and probes, cache scope and invalidation, batch mapping and caller isolation, OpenRouter failure and recovery timing, authenticated maintenance paths, invalid pagination, health degradation and failed or concurrent index rebuilds.

The full Flask route maps were compared against the baseline with external services disabled. All 99 existing URL rules and method sets remained, with one added readiness rule. Eight representative legacy and v1 GET responses returned matching status and parsed payloads after excluding volatile fields such as timestamps. This check covers corpus metadata, chapter listings including filtering, paginated sutras, works and ping. It does not establish equivalence for every request payload.

## Deployment and package decisions

On Linux, install backend/requirements-production.txt and run `gunicorn -c gunicorn.conf.py app:app` from backend. The profile starts one process with four threads, loads the model after fork and emits JSON access records with status, duration and worker PID. Adjust WEB_CONCURRENCY and WSGI_THREADS using measured memory headroom and actual query mix. The worker timeout controls worker supervision. The example nginx configuration listens on loopback behind the site's TLS and identity gateway. Its 20 requests/second shared limit, burst of 20 and 1 MiB body cap are starting settings for staging. Validate these against legitimate payloads and the upstream identity model.

Set OPERATOR_API_TOKEN through the server secret store to enable operator authorization. Existing installations leave it unset by default for client compatibility. The authenticated gateway or server-side client should supply it only for authorized operations. Never place it in frontend build variables. Set CORS_ORIGINS to the deployed frontend origins. Route basic uptime checks to ping, core traffic readiness to ready and graph-write dependency checks to the Neo4j health endpoint. Forward server logs to the deployment's error tracker, aggregate latency by route at the gateway and alert separately on timeouts, 429s, fallback use and server errors.

Gunicorn is the sole additional deployment requirement. The Neo4j driver already owns pooling, managed transactions and transient retry behavior. The repository uses batched Cypher UNWIND and MERGE. SQLAlchemy offers no benefit to these graph operations. Worker-local caches eliminate repeated model inference without a network hop. Redis becomes worthwhile when shared invalidation or distributed admission control is required. The existing synchronous index endpoint returns final statistics. A durable queue would need a job-status contract, durable inputs and an agreed restart/retry policy. No asynchronous job API was introduced.

## Release limitations

- Linux Gunicorn and nginx were not available for a production-stack test. Operator identity integration, proxy limits, TLS, cluster-wide limits and external error tracking require deployment validation.
- The installed environment passed pip check for dependency compatibility. The package index exposed no installable pip-audit distribution locally. The new CI audit must run against a reachable advisory service. Requirements currently specify ranges and the optional ML environment differs from the minimal install. Audit and pin the actual release image as well.
- Live graph writes, uniqueness constraints, query plans, database-specific indexes and rollback behavior under failover remain unverified. Validate on a disposable Neo4j clone with representative graph size, PROFILE representative traversals, and check duplicate identifiers before creating uniqueness constraints. A bulk sync can commit earlier batches before a later batch fails.
- Graph caches, model backoff, authorization configuration and active retrieval snapshots are process-local. Keep one worker for on-demand rebuild deployments until every worker can refresh from a shared versioned snapshot. Cross-process idempotency keys and distributed invalidation remain open.
- Both database managers can create pools. Budget total connections across workers and replicas. Some diagnostics still perform remote queries and some legacy errors expose exception text. Rate-limit expensive endpoints and review the remaining error responses before exposing them publicly.
- Broad import-time initialization, open-ended version ranges and two generations of API wrappers remain. Further consolidation requires caller-level contract fixtures. The tests cover the touched paths and existing retrieval evaluation, rather than every endpoint or browser flow.
- Test the final release image with representative Tamil and English queries, realistic cache-hit ratios, full-size data, provider failures and in-progress rebuilds. Track per-route p99, peak worker RSS, queue delay and fallback/error rates over a sustained run before selecting replica counts.

## Reproduction

Set PYTHONPATH to the absolute backend directory and FLASK_ENV to testing. Execute the scripts with the project virtual environment. Run `python -m pytest backend/tests -q` for the regression suite. Set TESTING_OFFLINE=true for the deterministic fallback suite.

| Script | Workload |
|---|---|
| backend/evaluation/benchmark_corpus.py | 512 warm Flask-blueprint reads per concurrency level |
| backend/evaluation/benchmark_http.py | Five routes over loopback HTTP at four and 32 clients |
| backend/evaluation/benchmark_semantic.py | Four repeated warm queries and distinct query strings at one and four clients |
