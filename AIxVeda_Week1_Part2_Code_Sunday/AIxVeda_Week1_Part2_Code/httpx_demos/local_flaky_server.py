"""A tiny fake of httpbin, for when the venue network blocks httpbin.org.
Run in its own terminal:  python local_flaky_server.py
Endpoints: /json  /delay/<seconds>  /status/<code>  /flaky (fails twice, then 200)
"""
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

state = {"flaky_calls": 0}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: dict | str = "", headers: dict | None = None):
        payload = body if isinstance(body, str) else json.dumps(body)
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(payload.encode())

    def do_GET(self):
        path = self.path
        if path == "/json":
            self._send(200, {"slideshow": {"title": "local fake"}})
        elif path.startswith("/delay/"):
            time.sleep(float(path.split("/")[2]))
            self._send(200, {"delayed": True})
        elif path.startswith("/status/"):
            code = int(path.split("/")[2])
            self._send(code, {"status": code}, {"Retry-After": "1"} if code == 429 else None)
        elif path == "/flaky":
            state["flaky_calls"] += 1
            if state["flaky_calls"] % 3 != 0:
                self._send(503, {"error": "try again"})
            else:
                self._send(200, {"ok": True})
        else:
            self._send(404, {"error": "not found"})

    def log_message(self, *args):  # keep the terminal quiet
        pass


if __name__ == "__main__":
    print("Fake httpbin on http://localhost:9000  (Ctrl+C to stop)")
    ThreadingHTTPServer(("0.0.0.0", 9000), Handler).serve_forever()
