import os
import unittest

from fastapi.testclient import TestClient

from main import app


class Smoke(unittest.TestCase):
    client = TestClient(app)

    def test_health(self):
        self.assertEqual(self.client.get("/health").json()["service"], "atoms-research")

    def test_example(self):
        response = self.client.post("/api/v1/demo", json={"query": "What are embeddings?"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("Guide 1", " ".join(response.json()["lines"]))

    def test_invalid(self):
        for value in (" ", "x" * 301):
            self.assertEqual(self.client.post("/api/v1/demo", json={"query": value}).status_code, 422)

    def test_origin(self):
        origin = os.getenv("FRONTEND_URL", "http://localhost:5173").rstrip("/")
        for host, expected in [(origin, 200), ("https://untrusted.invalid", 400)]:
            headers = {"Origin": host, "Access-Control-Request-Method": "POST"}
            self.assertEqual(self.client.options("/api/v1/demo", headers=headers).status_code, expected)


    def test_youtube_topics(self):
        result = self.client.post("/api/v1/demo", json={"query": "AI Shorts"}).json()["lines"]
        self.assertEqual(len(result), 2)
        self.assertIn("offline", result[1])
        self.assertIn("80/100", result[1])
        self.assertIn("forget", result[0])

    def test_empty_topic(self):
        result = self.client.post("/api/v1/demo", json={"query": "Gardening"}).json()["lines"]
        self.assertIn("No sample topics", result[0])
