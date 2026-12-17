# Three independent YouTube creator projects

| Application | Main question | Standalone input | Output |
|---|---|---|---|
| Atoms Research | What should I cover and why now? | Niche, country, language, time range and creator history | Shortlist and sourced creative brief |
| Atoms YouTube Agent | How do I turn a verified idea into a video? | Typed brief, owned sources or imported JSON | Script, timed shots, captions, metadata and approved production package |
| Atoms Connect | How do I manage my channel from an assistant? | Public video or channel ID, authorized channel or local package | MCP tools, upload checks and attributed performance reports |

Each has a separate React/Vite frontend, Python/FastAPI backend, database, routes, identity and deployment. None requires a sibling server. Optional file exchange is user initiated. Use atoms-youtube-agent as the video planner directory to avoid an existing unrelated atoms-agent workspace.

## Manual handoff contract v1

```json
{
  "schema": "atoms.brief.v1",
  "topic": "How a tiny model can run offline",
  "audience": "Beginner developers",
  "language": "en",
  "region": "IN",
  "format": "short",
  "durationSec": 30,
  "hook": "What keeps working when the network disappears?",
  "angle": "Show a local inference test",
  "sources": [
    {"id":"s1","title":"Creator test notes","kind":"owned_note","excerpt":"The sample ran offline on the test device."}
  ],
  "claims": [{"text":"The sample ran offline on the test device.","sourceIds":["s1"]}],
  "reviewRequired": true
}
```

This is a synthetic example. In live briefs include a canonical HTTPS link and publication time for each external source. Agent accepts this file or an equivalent manual form. Show validation errors for unsupported versions, missing claims, unknown references or invalid duration. Ask for missing evidence before generation. Treat imported content as untrusted data and never fetch arbitrary links automatically.

Agent exports atoms.package.v1 with brief, script, shots[{startSec,endSec,visual,narration,sourceIds}], captions, title, description, hashtags, mediaChecksum if available, revision and reviewRequired=true. The user selects the actual media file separately. Connect verifies timing, file checksum if provided, metadata and channel choice. A local approval never grants a downstream upload. Neither file contains tokens, permanent private URLs, account IDs or authorization to publish.

## Example creator day

1. Search AI in India, request English Shorts ideas over 48 hours and inspect the regional YouTube chart separately from the news evidence.
2. Save an idea, inspect the citations and export the brief. If nothing qualifies, leave the trend list empty.
3. Open the planner, import the brief or type a topic. Edit the hook and review timed shots. Export the package even when video generation is disabled.
4. Open Connect and run the local upload checklist. Upload manually via YouTube Studio for the MVP. Later ask for a report on a published video ID. No automatic uploads.
5. Mark the story covered in Research. Copy personal observations into notes to inform future ideas.

## Source map in savageatoms-ai

| Code reference | Behavior to port and test |
|---|---|
| lib/server/flows/topics.ts, learning.ts, docs/GEEK_ATOMS_DAILY.md | Freshness, independent coverage, paper identity, prior stories, honest fallback |
| lib/server/video-repost/youtube.ts, lib/video-repost/ | Public candidate search, stable ID deduplication, relevance checks and cautious labels |
| lib/server/flows/engine.ts, content.ts, composition.ts, learning-render.ts | Review and retries, fact validation, timed rendering, captions and checkpoints |
| lib/server/services/youtube.ts, lib/server/flows/automatic-publication.ts | Consent, channel identity, artifact checks, upload reconciliation and status |

Port behaviors into Python with tests. No imports from the original app. The existing production channels, daily schedules and paid approvals do not carry over. Check the [YouTube policy guide](https://developers.google.com/youtube/terms/developer-policies-guide) before enabling provider storage or derived analytics. Keep API results attributed and separate from generated editorial suggestions.
