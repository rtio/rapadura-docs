"""Exercise the actual nginx image through its port on loopback."""
from http.client import HTTPConnection
from pathlib import Path
import subprocess
import time
import unittest


class ImageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        container = subprocess.check_output(["docker", "run", "--rm", "-d", "-p", "127.0.0.1::8080", "rapadura-docs:check"], text=True).strip()
        cls.addClassCleanup(subprocess.run, ["docker", "stop", container], check=True, stdout=subprocess.DEVNULL)
        binding = subprocess.check_output(["docker", "port", container, "8080/tcp"], text=True).strip()
        cls.port = int(binding.rsplit(":", 1)[1])
        for attempt in range(50):
            try:
                if cls.get("/readyz")[0] == 200:
                    return
            except OSError:
                pass
            time.sleep(.1)
        raise RuntimeError("nginx did not become ready")

    @classmethod
    def get(cls, path, host="agents.rapadura.net", **headers):
        conn = HTTPConnection("127.0.0.1", cls.port, timeout=3)
        try:
            conn.request("GET", path, headers={"Host": host, **headers})
            response = conn.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            conn.close()

    def test_published_bytes_and_cache(self):
        for url, file in [("/docs/", "index.html"),
                          ("/docs/?lang=en", "index.en.html"), ("/docs/?lang=pt", "index.html"),
                          ("/docs/?lang=unknown", "index.html"), ("/docs/en/", "en/index.html"),
                          ("/docs/en/getting-started", "en/getting-started.html"),
                          ("/docs/staff/en/apps.html", "staff/en/apps.html"),
                          ("/docs/staff/en/apps.md", "staff/en/apps.md"),
                          ("/docs/assets/docs.js", "assets/docs.js"),
                          ("/docs/assets/agents/claudecode-color.svg", "assets/agents/claudecode-color.svg"),
                          *((f"/{name}", name) for name in ("llms.txt", "skill.md", "robots.txt", "sitemap.xml", "favicon.svg"))]:
            with self.subTest(url=url):
                status, headers, body = self.get(url, **{"If-Modified-Since": "Thu, 31 Dec 2037 23:59:59 GMT"})
                self.assertEqual(status, 200)
                self.assertEqual(body, (Path("site") / file).read_bytes())
                self.assertEqual(headers.get("Cache-Control"), "no-cache")
                self.assertNotIn("ETag", headers)
                if file.endswith(".js"):
                    self.assertIn("javascript", headers["Content-Type"])
                if file.endswith(".svg"):
                    self.assertEqual(headers["Content-Type"], "image/svg+xml")

    def test_routes_and_host_isolation(self):
        self.assertEqual(self.get("/docs/en/index.html?lang=en")[1]["Location"], "/docs/en/?lang=en")
        for path in ("/docs/.env", "/docs/en/admin.html", "/docs/operations/", "/docs/recipe-services/",
                     "/docs/security-upgrade.md", "/docs/missing", "/v1/sites", "/mcp", "/oauth/authorize", "/dl/keys", "/install.sh"):
            with self.subTest(path=path):
                self.assertEqual(self.get(path)[0], 404)
        self.assertEqual(self.get("/docs/", host="foreign.example")[0], 404)


if __name__ == "__main__":
    unittest.main()
