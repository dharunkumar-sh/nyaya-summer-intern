"""Linux deployment defaults. Start in backend with gunicorn -c gunicorn.conf.py app:app."""
import os

bind = os.getenv("BIND", "127.0.0.1:5000")
workers = int(os.getenv("WEB_CONCURRENCY", "1"))
worker_class = "gthread"
threads = int(os.getenv("WSGI_THREADS", "4"))
preload_app = False
timeout = int(os.getenv("WORKER_TIMEOUT", "120"))
graceful_timeout = int(os.getenv("GRACEFUL_TIMEOUT", "30"))
accesslog = "-"
errorlog = "-"
access_log_format = '{"method":"%(m)s","status":%(s)s,"duration_us":%(D)s,"pid":"%(p)s"}'
raw_env = ["FLASK_ENV=production"]
