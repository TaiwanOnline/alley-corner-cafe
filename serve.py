"""Local preview server for the 巷口咖啡店 app.

Serves the static app and makes sure .webmanifest is sent with the
correct MIME type so the browser recognises the PWA manifest.

    python3 serve.py            # http://localhost:3000
"""
import http.server
import mimetypes
import os
import socketserver

PORT = int(os.environ.get("PORT", "3000"))
ROOT = os.path.dirname(os.path.abspath(__file__))

mimetypes.add_type("application/manifest+json", ".webmanifest")
mimetypes.add_type("text/javascript", ".js")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        # the service worker should always see fresh files during development
        if self.path.endswith((".html", ".js", ".webmanifest", "/")):
            self.send_header("Cache-Control", "no-cache")
        self.send_header("Service-Worker-Allowed", "/")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    with Server(("0.0.0.0", PORT), Handler) as httpd:
        print(f"serving {ROOT} on http://0.0.0.0:{PORT}")
        httpd.serve_forever()
