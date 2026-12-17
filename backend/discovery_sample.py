"""Public, deterministic demonstration. All observations and publishers are fictional."""

import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from fractions import Fraction
from typing import Protocol

AS_OF = datetime(2026, 12, 17, 12, tzinfo=UTC)


@dataclass(frozen=True)
class Observation:
    story: str
    headline: str
    publisher: str
    origin: str  # Original publisher group, including on syndicated copies
    published_at: datetime
    excerpt: str


def observation(story, headline, publisher, hours, excerpt, origin=None):
    return Observation(story, headline, publisher, origin or publisher,
                       AS_OF - timedelta(hours=hours), excerpt)


OBSERVATIONS = (
    observation("offline-model", "An offline AI model on a test device", "Lab Journal", 12,
                "The demonstration ran offline on one test device."),
    observation("offline-model", "An offline AI model on a test device", "Device Review", 20,
                "One test device completed the local task without a network connection."),
    observation("offline-model", "An offline AI model on a test device", "Morning Digest", 2,
                "The demonstration ran offline on one test device.", origin="Lab Journal"),
    observation("offline-model", "An offline AI model on a test device", "Archive News", 49,
                "An earlier account described a device trial."),
    observation("soft-grip", "Robotics lab trials a soft gripper", "Lab Journal", 6,
                "The prototype lifted a foam block in the lab."),
    observation("soft-grip", "Robotics lab trials a soft gripper", "Device Review", 18,
                "A second observer recorded a lift with the foam block."),
    observation("rover-path", "Space rover tests two routes", "Field Report", 10,
                "The rover navigated a marked turn on the test course."),
    observation("rover-path", "Space rover tests two routes", "Device Review", 21,
                "A second run completed the turn on the same course."),
)


def words(text):
    return set(re.findall(r"[^\W_]+", text.casefold()))


def rank_observations(observations, niche, window_hours, as_of, covered=(), near_matches=()):
    terms = words(niche)
    groups = defaultdict(dict)
    for source in observations:
        age = as_of - source.published_at
        if (source.story in covered or source.publisher != source.origin
                or not timedelta(0) <= age <= timedelta(hours=window_hours)):
            continue
        existing = groups[source.story].get(source.origin)
        if existing is None or (source.published_at, source.excerpt) > (existing.published_at, existing.excerpt):
            groups[source.story][source.origin] = source

    topics = []
    for story, publishers in groups.items():
        sources = sorted(publishers.values(), key=lambda s: (-s.published_at.timestamp(), s.origin))
        matched = terms & words(" ".join(s.headline + " " + s.excerpt for s in sources))
        if len(sources) < 2 or not matched:
            continue
        newest = sources[0].published_at
        age_seconds = Fraction((as_of - newest).total_seconds())
        components = {
            "freshness": 40 * (1 - age_seconds / (window_hours * 3600)),
            "corroboration": min(30, len(sources) * 10),
            "relevance": Fraction(20 * len(matched), len(terms)),
            "novelty": 0 if story in near_matches else 10,
        }
        topics.append({
            "id": story, "title": sources[0].headline, "newestAt": newest,
            "priority": round(sum(components.values())),
            "components": {k: round(float(v), 2) for k, v in components.items()},
            "sources": [{"publisher": s.publisher, "publishedAt": s.published_at,
                         "excerpt": s.excerpt} for s in sources],
        })
    return sorted(topics, key=lambda t: (-t["priority"], -t["newestAt"].timestamp(), t["id"]))


class ProviderUnavailable(Exception):
    """Adapters translate transient failures to this sanitized boundary."""


class SampleProviders(Protocol):
    def chart(self) -> list[dict]: ...
    def news(self) -> tuple[Observation, ...]: ...


class FrozenProviders:
    def chart(self):
        return [{"title": "A field test on one device", "channel": "Sample Field Lab",
                 "region": "IN", "observedAt": AS_OF, "views": None}]

    def news(self):
        return OBSERVATIONS


def sample_run(providers: SampleProviders, niche, window_hours, limit):
    status = {"youtube": "ok", "news": "ok"}
    try:
        chart = providers.chart()
    except ProviderUnavailable:
        chart = []
        status["youtube"] = "unavailable"
    try:
        topics = rank_observations(providers.news(), niche, window_hours, AS_OF)[:limit]
    except ProviderUnavailable:
        topics = []
        status["news"] = "unavailable"
    if all(value == "unavailable" for value in status.values()):
        raise ProviderUnavailable
    return {"mode": "sample", "asOf": AS_OF, "status": "partial" if "unavailable" in status.values() else "complete",
            "providerStatus": status, "chart": chart, "topics": topics}
