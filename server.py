#!/usr/bin/env python3
"""Hello World v2 — Linear-style design with auto-reload. Serves on port 8080."""

import socket
import hashlib
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

HTML_FILE = Path(__file__).parent / "v2" / "index.html"

def get_html():
    return HTML_FILE.read_bytes() if HTML_FILE.exists() else b"<h1>File not found</h1>"

def get_version():
    return hashlib.md5(get_html()).hexdigest()[:8]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/version":
            ver = get_version()
            body = f'{{"version": "{ver}"}}'.encode()
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            html = get_html()
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)

    def log_message(self, format, *args):
        pass

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

if __name__ == "__main__":
    port = 8080
    ip = get_local_ip()
    print(f"http://{ip}:{port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
