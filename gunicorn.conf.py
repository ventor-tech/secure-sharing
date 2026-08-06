"""Gunicorn configuration for Secure Sharing."""
import multiprocessing
import os

# WSGI entry point (wsgi.py exposes `application`)
wsgi_app = 'wsgi:application'

bind = os.environ.get('GUNICORN_BIND', '0.0.0.0:8000')

# This app is light and I/O bound, so a few workers saturate it.
#
# The cap matters. Inside a container `multiprocessing.cpu_count()` reports
# the *host* core count, so on a large machine this spawns dozens of always
# resident workers and hundreds of MB at idle. The previous uWSGI config
# used `cheaper = 1` and kept a single worker resident when idle.
MAX_WORKERS = 4
workers = int(
    os.environ.get(
        'GUNICORN_WORKERS',
        min(multiprocessing.cpu_count() + 1, MAX_WORKERS)
    )
)

# Recycle workers periodically to bound memory growth
max_requests = 1000
max_requests_jitter = 100

timeout = 30
graceful_timeout = 30
keepalive = 5

accesslog = '-'
errorlog = '-'
loglevel = os.environ.get('GUNICORN_LOG_LEVEL', 'info')
