import json
import unittest
from app import application, VERSION, MESSAGE

class ApplicationTest(unittest.TestCase):
    def request(self, path, method="GET"):
        response = {}
        def start(status, headers):
            response.update(status=status, headers=dict(headers))
        body = b"".join(application({"PATH_INFO":path, "REQUEST_METHOD":method}, start))
        return response, body

    def test_home(self):
        r, body = self.request("/")
        self.assertEqual(r["status"], "200 OK")
        self.assertIn(VERSION, body.decode())
        self.assertIn(MESSAGE, body.decode())

    def test_health(self):
        r, body = self.request("/health")
        self.assertEqual(r["status"], "200 OK")
        self.assertEqual(json.loads(body), {"status":"ok", "version":VERSION})

    def test_missing(self):
        r, _ = self.request("/missing")
        self.assertEqual(r["status"], "404 Not Found")

    def test_head(self):
        r, body = self.request("/", "HEAD")
        self.assertEqual(r["status"], "200 OK")
        self.assertEqual(body, b"")

    def test_wrong_method(self):
        r, _ = self.request("/", "POST")
        self.assertEqual(r["status"], "405 Method Not Allowed")

if __name__ == "__main__":
    unittest.main()
