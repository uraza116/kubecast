"""Demo web app: a small fake server whose load kubecast learns to forecast."""

import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from prometheus_client import Counter, generate_latest

REQUESTS = Counter("demo_requests_total", "counter to count total number of requests")


def do_work() -> str:
    """Use some CPU by hashing the same value again and again."""
    digest = b"kubecast"
    for _ in range(20000):
        digest = hashlib.sha256(digest).digest()
    return digest.hex()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/work":
            do_work()
            REQUESTS.inc()
            self.reply(b"Successful request")
        elif self.path == "/metrics":
            self.reply(generate_latest())
        else:
            self.send_error(404)

    def reply(self, body: bytes):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("demo app listening on :8000", flush=True)
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
