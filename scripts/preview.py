"""Local preview of the web page, before deploying it.

Serves the HTML pages and web/assets/ from this working copy, and forwards the
API calls (/api/*, /auth, /internal/*, /healthz) to the live Sprite, because
Box, Pinecone and AgentMail are only reachable from inside the Sprite. The page
you see is local; the data is real. Cookies and redirects are passed through so
sign-in works on http://localhost.

    python3 scripts/preview.py            # open http://localhost:8765 (not 127.0.0.1: cookie host)
    ROOST_URL=https://... PORT=9000 python3 scripts/preview.py

Signing in here creates a real account on the live Sprite; delete it from the
page when you're done.
"""

import os
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "web"
UPSTREAM = os.environ.get("ROOST_URL", "https://roost-b6xbd.sprites.app").rstrip("/")
PORT = int(os.environ.get("PORT", "8765"))
FORWARD = {"x-roost-token", "x-requested-with", "x-filename", "content-type", "cookie"}
TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".woff2": "font/woff2",
    ".txt": "text/plain; charset=utf-8",
}


def _upstream_path(path):
    return path in ("/api", "/internal", "/auth", "/healthz") or path.startswith(("/api/", "/internal/"))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # hand redirects (sign-in links) back to the browser


_opener = urllib.request.build_opener(_NoRedirect)


def _passthrough(headers):
    """Cookies and redirects from the Sprite, made to work on http://localhost."""
    out = [("Set-Cookie", c.replace("; Secure", "")) for c in headers.get_all("Set-Cookie") or []]
    if headers.get("Location"):
        out.append(("Location", headers["Location"]))
    return out


class Preview(BaseHTTPRequestHandler):
    def _reply(self, status, body, content_type, extra=()):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        for name, value in extra:
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _forward(self):
        length = int(self.headers.get("Content-Length") or 0)
        req = urllib.request.Request(
            UPSTREAM + self.path,
            data=self.rfile.read(length) if length else None,
            method=self.command,
            headers={k: v for k, v in self.headers.items() if k.lower() in FORWARD},
        )
        try:
            with _opener.open(req, timeout=120) as r:
                self._reply(r.status, r.read(), r.headers.get("Content-Type", "application/json"), _passthrough(r.headers))
        except urllib.error.HTTPError as e:
            self._reply(e.code, e.read(), e.headers.get("Content-Type", "application/json"), _passthrough(e.headers))
        except urllib.error.URLError as e:
            self._reply(502, f'{{"error": "preview could not reach {UPSTREAM}: {e.reason}"}}'.encode(),
                        "application/json")

    def do_GET(self):
        path = self.path.partition("?")[0]
        if _upstream_path(path):
            return self._forward()
        if path in ("/", "/index.html") or path.startswith("/assets/"):
            local = ROOT / ("index.html" if path == "/" else path.lstrip("/"))
            if local.resolve().is_relative_to(ROOT) and local.is_file():  # no path escapes
                return self._reply(200, local.read_bytes(), TYPES.get(local.suffix, "application/octet-stream"))
        if path == "/assets" or path.startswith("/assets/"):
            return self._reply(404, b'{"error": "not found"}', "application/json")
        self._reply(404, (ROOT / "404.html").read_bytes(), TYPES[".html"])

    def do_POST(self):
        if _upstream_path(self.path.partition("?")[0]):
            return self._forward()
        self._reply(404, b'{"error": "not found"}', "application/json")


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Preview)
    print(f"roost preview on http://localhost:{PORT} (API -> {UPSTREAM})", flush=True)
    server.serve_forever()
