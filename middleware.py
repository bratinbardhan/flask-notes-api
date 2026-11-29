import time
from flask import g, request


def register_request_logger(app):
    @app.before_request
    def _start():
        g.req_start = time.perf_counter()

    @app.after_request
    def _log(response):
        elapsed_ms = (time.perf_counter() - getattr(g, "req_start", time.perf_counter())) * 1000
        print(f"{request.method} {request.path} -> {response.status_code} ({elapsed_ms:.1f}ms)")
        response.headers["X-Response-Time-Ms"] = f"{elapsed_ms:.1f}"
        return response
