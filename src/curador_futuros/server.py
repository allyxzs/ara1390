"""Local HTTP server on 127.0.0.1:13900 (stdlib only)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import curate, demo
from .web import PAGE

PORT = 13900


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGE)
        elif self.path == "/api/health":
            self._send(200, "application/json", f'{{"ok":true,"agente":"ara1390","porta":{PORT}}}')
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(demo()))
        else:
            self._send(404, "application/json", '{"error":"not found"}')

    def do_POST(self):
        if self.path != "/api/curate":
            self._send(404, "application/json", '{"error":"not found"}')
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
            result = curate(payload["scenarios"])
            self._send(200, "application/json", json.dumps(result))
        except Exception as exc:  # invalid input
            self._send(400, "application/json", json.dumps({"error": str(exc)}))

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1390 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
