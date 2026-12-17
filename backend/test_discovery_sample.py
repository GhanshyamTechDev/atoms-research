import unittest
from dataclasses import replace
from datetime import timedelta
from unittest.mock import Mock

from fastapi.testclient import TestClient

from discovery_sample import AS_OF, OBSERVATIONS, FrozenProviders, ProviderUnavailable, rank_observations, sample_run
from main import app


class EvidenceTests(unittest.TestCase):
    def test_frozen_score_and_provenance(self):
        result = TestClient(app).post("/api/v1/demo/discovery", json={"niche": "AI"})
        self.assertEqual(result.status_code, 200)
        data = result.json()
        self.assertEqual(data["mode"], "sample")
        topic, = data["topics"]
        self.assertEqual(topic["priority"], 80)
        self.assertEqual(topic["components"], dict(freshness=30, corroboration=20, relevance=20, novelty=10))
        self.assertEqual([s["publisher"] for s in topic["sources"]], ["Lab Journal", "Device Review"])

    def test_input_order_duplicate_and_future(self):
        original = rank_observations(OBSERVATIONS, "AI", 48, AS_OF)
        future = replace(OBSERVATIONS[0], published_at=AS_OF + timedelta(hours=1))
        extra = [future, OBSERVATIONS[0], *reversed(OBSERVATIONS)]
        self.assertEqual(rank_observations(extra, "AI", 48, AS_OF), original)

    def test_coverage_and_relevance(self):
        self.assertFalse(rank_observations(OBSERVATIONS, "AI", 48, AS_OF, covered={"offline-model"}))
        near, = rank_observations(OBSERVATIONS, "offline unrelated", 48, AS_OF, near_matches={"offline-model"})
        self.assertEqual(near["priority"], 60)
        self.assertFalse(rank_observations(OBSERVATIONS, "botany", 48, AS_OF))

    def test_only_independent_evidence_qualifies(self):
        self.assertFalse(rank_observations((OBSERVATIONS[0], OBSERVATIONS[2]), "AI", 48, AS_OF))

    def test_invalid_parameters(self):
        client = TestClient(app)
        for fields in ({"windowHours": 0}, {"limit": 11}, {"niche": " "}, {"ownerId": "other"}):
            self.assertEqual(client.post("/api/v1/demo/discovery", json={"niche": "AI", **fields}).status_code, 422)

    def test_chart_statistics_do_not_change_editorial_score(self):
        providers = Mock(wraps=FrozenProviders())
        providers.chart.return_value = [{"views": 9999999}]
        self.assertEqual(sample_run(providers, "AI", 48, 10)["topics"][0]["priority"], 80)

    def test_partial_and_total_failure(self):
        providers = Mock(wraps=FrozenProviders())
        providers.chart.side_effect = ProviderUnavailable()
        partial = sample_run(providers, "AI", 48, 10)
        self.assertEqual(partial["status"], "partial")
        self.assertEqual(partial["providerStatus"], {"news": "ok", "youtube": "unavailable"})
        self.assertEqual(partial["topics"][0]["priority"], 80)
        self.assertEqual(partial["chart"], [])
        providers.news.side_effect = ProviderUnavailable("internal-only detail")
        app.dependency_overrides[FrozenProviders] = lambda: providers
        self.addCleanup(app.dependency_overrides.pop, FrozenProviders)
        response = TestClient(app).post("/api/v1/demo/discovery", json={"niche": "AI"})
        self.assertEqual(response.status_code, 503)
        self.assertTrue(response.json()["error"]["retryable"])
        self.assertNotIn("internal-only", response.text)
