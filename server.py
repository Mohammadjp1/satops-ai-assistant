#!/usr/bin/env python3
"""SatOps AI Assistant -- web server.

Pure Python 3 standard library (http.server). No pip installs, no API keys,
fully offline.

Run:
    python3 server.py

Then open http://localhost:8000 in a browser.

Endpoints:
    GET  /        -> the chat web UI (index.html)
    GET  /health  -> {"status": "ok"}
    POST /chat    -> JSON in  {"message": "...", "context": "<entry id or null>"}
                     JSON out {"answer": ..., "topic": ..., "entry_id": ...,
                               "score": ..., "confidence": ...}
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from engine import answer_question

HOST = os.environ.get("SATOPS_HOST", "127.0.0.1")
PORT = int(os.environ.get("SATOPS_PORT", "8000"))
BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"
MAX_BODY_BYTES = 64 * 1024


class SatOpsHandler(BaseHTTPRequestHandler):
    server_version = "SatOpsAI/1.0"

    # -- helpers ---------------------------------------------------------
    def _send_bytes(self, body, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, payload, status=200):
        self._send_bytes(
            json.dumps(payload).encode("utf-8"),
            "application/json; charset=utf-8",
            status=status,
        )

    # -- routes ----------------------------------------------------------
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            try:
                body = INDEX_FILE.read_bytes()
            except OSError:
                self._send_json({"error": "index.html not found"}, status=500)
                return
            self._send_bytes(body, "text/html; charset=utf-8")
        elif self.path == "/health":
            self._send_json({"status": "ok"})
        else:
            self._send_json({"error": "not found"}, status=404)

    def do_POST(self):
        if self.path != "/chat":
            self._send_json({"error": "not found"}, status=404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > MAX_BODY_BYTES:
            self._send_json({"error": "invalid request body size"}, status=400)
            return

        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            self._send_json({"error": "request body must be valid JSON"}, status=400)
            return

        message = payload.get("message") or payload.get("question") or ""
        if not isinstance(message, str):
            self._send_json({"error": "'message' must be a string"}, status=400)
            return
        context = payload.get("context")
        if context is not None and not isinstance(context, str):
            context = None

        result = answer_question(message, context_entry_id=context)
        self._send_json(result)

    # Keep the console log concise.
    def log_message(self, fmt, *args):
        print("[satops] " + (fmt % args), flush=True)


def main():
    server = ThreadingHTTPServer((HOST, PORT), SatOpsHandler)
    print("SatOps AI Assistant running at http://localhost:{}/".format(PORT), flush=True)
    print("Press Ctrl+C to stop.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
