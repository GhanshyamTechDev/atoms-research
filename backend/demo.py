import re

NOTES = [
    "Embeddings represent text as vectors for similarity search.",
    "Object storage keeps original files available for reindexing.",
    "Citations connect answer claims to a specific passage and page.",
]


def respond(query: str) -> list[str]:
    if not re.search(r"\b(embeddings|storage|citations)\b", query.lower()):
        return ideas(query)
    terms = set(re.findall(r"[a-z]{4,}", query.lower()))
    hits = [f"Guide {i} · {note}" for i, note in enumerate(NOTES, 1)
            if terms.intersection(re.findall(r"[a-z]+", note.lower()))]
    return hits or ["No supporting passage found."]


# Fictional fixtures. No provider call or claim about real popularity.
STORIES = [
    ("AI", "Can a small AI model work offline?", 12, 2, False, "Run a tiny model, then disconnect Wi-Fi."),
    ("AI", "Why AI assistants forget instructions", 20, 3, False, "Test one instruction across two conversations."),
    ("Robotics", "How a robot senses a soft grip", 6, 2, False, "Compare an egg with a tennis ball."),
    ("Space", "How a rover chooses a safe path", 24, 2, False, "Start with a fork in a rocky trail."),
    ("AI", "Old story", 49, 3, False, ""),
    ("AI", "Unconfirmed story", 4, 1, False, ""),
    ("AI", "Previously used story", 2, 3, True, ""),
]


def ideas(query: str) -> list[str]:
    tokens = set(re.findall(r"[a-z]+", query.lower()))
    rows = []
    for niche, topic, age, publishers, used, hook in STORIES:
        if niche.lower() not in tokens or used or not 0 <= age <= 48 or publishers < 2:
            continue
        score = round(40 * (1 - age / 48) + 30 * min(1, publishers / 3) + 30)
        rows.append((score, f"{topic} · Sample priority {score}/100 · {publishers} fictional publishers · {age}h ago · Hook: {hook}"))
    return [line for _, line in sorted(rows, reverse=True)] or [
        "No sample topics match. Try AI, robotics or space."
    ]
