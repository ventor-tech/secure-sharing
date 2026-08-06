"""Gunicorn configuration for Secure Sharing."""
import multiprocessing
import os

# WSGI entry point (wsgi.py exposes `application`)
wsgi_app = 'wsgi:application'

bind = os.environ.get('GUNICORN_BIND', '0.0.0.0:8000')

# Mirrors the previous uWSGI setting of "one worker per core, plus one"
workers = int(
    os.environ.get('GUNICORN_WORKERS', multiprocessing.cpu_count() + 1)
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
