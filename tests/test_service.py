import json
import os
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from auth import token_hash


class ServiceRoutesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.data = Path(cls.tmp.name)
        cls._old_data = os.environ.get("ROOST_DATA")
        os.environ["ROOST_DATA"] = str(cls.data)
        (cls.data / "token.sha256").write_text(token_hash("t0ken") + "\n")
        import service
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), service.Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        if cls._old_data is None:
            os.environ.pop("ROOST_DATA", None)
        else:
            os.environ["ROOST_DATA"] = cls._old_data
        cls.tmp.cleanup()

    def get(self, path, token=None, method="GET"):
        req = urllib.request.Request(self.base + path, method=method,
                                     headers={"X-Roost-Token": token} if token else {})
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                return r.status, r.headers, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.headers, e.read()

    def test_page_is_served_with_csp(self):
        status, headers, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertTrue(headers["Content-Type"].startswith("text/html"))
        self.assertIn("default-src 'none'", headers["Content-Security-Policy"])
        self.assertIn(b'href="/assets/layout.css"', body)
        self.assertIn(b"Find the deadlines hiding in your paperwork.", body)

    def test_font_asset(self):
        status, headers, body = self.get("/assets/schibsted-grotesk.woff2")
        self.assertEqual((status, headers["Content-Type"]), (200, "font/woff2"))
        self.assertEqual(body[:4], b"wOF2")

    def test_shared_layout_stylesheet(self):
        status, headers, body = self.get("/assets/layout.css")
        self.assertEqual((status, headers["Content-Type"]), (200, "text/css; charset=utf-8"))
        self.assertEqual(headers["Cache-Control"], "no-cache")
        self.assertIn(b".wrap", body)

    def test_healthz_stays_plain(self):
        self.assertEqual(self.get("/healthz")[2], b"ok\n")

    def test_single_user_routes_are_gone(self):
        self.assertEqual(self.get("/nest", "t0ken")[0], 404)
        self.assertEqual(self.get("/ask?q=x", "t0ken")[0], 404)
        self.assertEqual(self.get("/ingest", "t0ken", method="POST")[0], 404)

    def test_head_only_on_static_routes(self):
        self.assertEqual(self.get("/", method="HEAD")[0], 200)
        self.assertEqual(self.get("/api/me", method="HEAD")[0], 405)

    def test_unknown_path(self):
        status, headers, body = self.get("/admin/missing?q=ignored")
        self.assertEqual((status, headers["Content-Type"]), (404, "text/html; charset=utf-8"))
        self.assertIn("default-src 'none'", headers["Content-Security-Policy"])
        self.assertIn(b'href="/assets/layout.css"', body)
        self.assertIn(b"<h1>Page not found</h1>", body)
        self.assertIn(b'href="/">Back to roost</a>', body)

    def test_head_missing_page(self):
        status, headers, body = self.get("/missing", method="HEAD")
        self.assertEqual((status, headers["Content-Type"], body), (404, "text/html; charset=utf-8", b""))
        self.assertGreater(int(headers["Content-Length"]), 0)

    def test_unknown_api_internal_and_asset_paths_keep_json(self):
        for path in ("/api", "/api/missing", "/internal", "/internal/missing", "/assets/missing.woff2"):
            with self.subTest(path=path):
                status, headers, body = self.get(path)
                self.assertEqual((status, headers["Content-Type"]), (404, "application/json"))
                self.assertEqual(json.loads(body), {"error": "Not found."})

    def test_missing_page_before_first_html_deploy(self):
        with patch("service.WEB", self.data):
            status, headers, body = self.get("/missing")
        self.assertEqual((status, headers["Content-Type"]), (404, "application/json"))
        self.assertEqual(json.loads(body), {"error": "Not found."})


if __name__ == "__main__":
    unittest.main()
