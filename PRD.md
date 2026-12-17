# Atoms Research · YouTube topic discovery and evidence-backed video briefs

**PRD v3.1 · 17 December 2026 · Implementation baseline for the independent Research application**

> A creator opens Research, discovers what is popular on YouTube and what is emerging in independent coverage, checks the sources, then leaves with an original video brief they can use immediately.

**Primary question** — “What should I make for my channel today, why now, and what can I responsibly say?”

**Release boundary** — Research ends with an editable, sourced brief. The creator can use it manually or import it into Atoms YouTube Agent. Script production, rendering, channel management and publishing remain separate. No sibling app, old production database or paid generation service is required.

### Reading order

1. [What works and what to build next](#delivery-baseline)
2. [Acceptance walkthrough](#acceptance-walkthrough)
3. [Milestones and implementation tickets](#milestones-and-implementation-tickets)
4. [Discovery experience](#discovery-experience) and [signal design](#signal-design)
5. [Backend contract](#backend-contract) and [data lifecycle](#data-lifecycle)
6. [Brief export contract](#brief-export-contract)
7. [Deployment and recovery](#deployment-and-recovery) and [release decision](#release-decision)

## Delivery baseline

| Area | Current evidence | Required next outcome |
|---|---|---|
| Local starter | React form, niche chips, sample ranking, FastAPI health and demo, responsive checks and six backend tests | Keep fast keyless sample access on /demo. |
| Hosting | Render Blueprint, Vercel configuration and CI files exist. Hosted proof is pending in PROJECT_STATUS.md. | Record release commit, passing CI, HTTPS URLs, deep link and wake-up test. |
| Live discovery | No live API calls in the starter | One live regional YouTube chart alongside independently sourced news. |
| Product | Sample results only | Private saves, discovery history, grounded chat and a downloadable brief. |
| Future | Separate document specification | Optional private library after the creator workflow is usable. |

**P0** covers AR-01 through AR-09 plus AR-12 release checks. AR-07 includes the watchlist data model and manual notes. **P1** covers AR-10 competitor coverage and AR-11 private documents. Repeat the relevant release checks for each increment. The first beta must work without R2, a connected YouTube channel or competitor tracking. Shooting for ₹0 is a design constraint for light personal use, never a guarantee of availability.

**Proposed defaults** in this document include thresholds, limits, regions and UX targets. Treat them as configurable decisions. Measure them on the actual deployment before raising caps.

## Acceptance walkthrough

Use a frozen clock of 2026-12-17 12:00 UTC. All example headlines and observations below are fictional test data.

1. A creator chooses AI, IN, English, Short, 48 hours and ten ideas. The region scopes the YouTube request. The news panel is marked global unless its feeds support regional filtering.
2. The chart adapter returns a test video. Display its attributed title, channel, direct link and observation time. A different panel shows two independent reports about a small offline AI model, published 12 and 20 hours ago. A syndicated copy and a 49-hour-old item add no weight.
3. With full keyword relevance and no previous coverage, the editorial score is 30 for freshness + 20 for corroboration + 20 for relevance + 10 for novelty = **80/100**. The card explains that score. Changing the chart view count must leave it unchanged.
4. The creator asks “Does the model work on all phones?” The excerpts describe one test device. Correct behavior is to state that the sources establish only that test, cite the passage and decline to generalize.
5. The creator saves the idea, writes an original angle, generates five title options and selects one. They edit the claim and review the supporting excerpt again. Download JSON and Markdown. Reopen the saved brief after a refresh.
6. Mark the topic covered. The same stable story ID disappears from new recommendations. A related story with a material update appears with a prior-coverage warning. Another account cannot see the saved brief or the first creator’s decision.
7. Repeat with the YouTube adapter unavailable. Report a partial result, preserve news and show a retry. With no eligible news, keep the chart visible and say “No independently confirmed stories in this window.” Never fill a live response with samples.

**First live acceptance** — Run the equivalent workflow on actual data without relying on a particular news event. A truthful empty state verifies filtering but does not demonstrate a successful cited brief. Use the deterministic fixture for repeatable CI and record live evidence separately.

## Milestones and implementation tickets

| Ticket | Work in order | Close when |
|---|---|---|
| AR-01 | Verify existing local setup, review Git tracking, baseline and CI. | No secrets, existing health and demo tests pass. |
| AR-02 | Deploy demo on Render and Vercel per ENGINEERING.md. | HTTPS niche example, nested refresh, CORS and wake-up verified. |
| AR-03 | Add settings, provider interfaces, user sessions and protected diagnostics. | Exact origins, missing-key failures and two-user isolation tested. |
| AR-04 | **First live proof** — on demand, query one YouTube region chart and two approved AI feeds. | Show a timestamped video link and a separately sourced idea, or truthful insufficient evidence. No PDF prerequisite. |
| AR-05 | Ship discovery dashboard, filters and YouTube Explorer. | Each card identifies provider, region or language where supported and retrieval time. |
| AR-06 | Normalize, deduplicate, rank independent news and exclude used topics. | Reprints, stale stories and prior scripts cannot inflate the list. |
| AR-07 | Persist saved topics, creator history, watchlists and draft notes. | Reopening restores the shortlist and an excluded topic stays excluded. |
| AR-08 | Add Qdrant retrieval and LangChain/Gemini research chat over permitted evidence. | Answer cites the correct source, abstains without evidence and respects ownership. |
| AR-09 | Produce editable YouTube briefs, five titles, hook, outline, keywords and hashtags. | Verified evidence and generated copy are distinguishable. Export passes the shared schema. |
| AR-10 | Compare creator notes with competitor coverage and explore content gaps. | Show supporting links, sample size and uncertainty. No channel suitability score. |
| AR-11 | Add optional PDF/TXT workspaces, R2 citations and index recovery. | Original page opens and deletion prevents future retrieval. |
| AR-12 | Validate quotas, safety, UX, cold start, recovery and deployment. | Record actual live evidence and rollback commit. |

**First sprint** · Close AR-01 to AR-04 before expanding the dashboard. If account access is pending, build deterministic fixtures and mocked adapters. Never label fixtures live.

## Discovery experience

1. On /discover choose niche or keywords, country, preferred language, intended output (Short or long-form), time window (24h, 48h or 7d) and requested ideas (1–10). Proposed defaults are AI, India, English, Shorts, 48h and 10. Make filters editable and preserve them per user. Output type guides drafting. A short duration alone does not identify an actual Short.
2. On Find topics show last successful refresh, timezone, remaining allowance and a provider status for each section. Use a region/category chart for Popular on YouTube, keyword search for Related videos and independent feeds for Emerging topics. Keep chart scope visible when the niche is narrower. Do not label chart results as a 48-hour trend. Apply local date filters explicitly.
3. Each news card shows headline, newest evidence time, independent source count, score breakdown, prior-coverage reason and an original angle. Each YouTube card shows the linked title, channel, date and available API counts with retrieval time. Missing counts remain unknown. Preserve API order for the chart. Never pad results to reach ten.
4. /topics/:id shows why now, evidence drawer, original URLs, related videos, questions worth answering and a proposed audience. Save, dismiss, mark covered, copy link, ask a follow-up or draft a brief. Editing generated text never alters evidence.
5. /watchlist stores public channel IDs and the creator’s own notes. Show current public uploads from selected channels with attribution. Use the official API, no scraping. A gap means “not seen in the reviewed sample.” Require user confirmation before treating a topic as previously published on their channel.
6. /chat supports questions like “Which robotics stories have two sources?” and “Which of my saved ideas have I already used?” The answer must cite the retrieved passages. /saved filters by niche, status and date. /briefs/:id edits, copies or downloads JSON and Markdown. /library supports additional personal documents. /settings covers quotas, themes, sign-out and deletion.

## Signal design

### YouTube discovery

Use the official [videos.list chart](https://developers.google.com/youtube/v3/docs/videos/list) with chart=mostPopular, regionCode and optional supported category. Use [search.list](https://developers.google.com/youtube/v3/docs/search/list) on explicit keyword requests with type=video, regionCode, relevanceLanguage and publishedAfter where appropriate. Resolve deduplicated video IDs with videos.list. Limit the first page to 10 candidates. One explicit request per search, no background polling. Region availability and preferred language do not prove viewer location or exact spoken language. Show unavailable charts as unavailable. Keep official chart results separate from independent ranking.

Use the [YouTube developer policy guide](https://developers.google.com/youtube/terms/developer-policies-guide) and [policies](https://developers.google.com/youtube/terms/developer-policies) as a release review. Do not combine YouTube statistics with news, embeddings or channel performance to create a viral score. Do not claim search growth without a separate valid time series. Display native statistics and links in their own attributed panel. Keep third-party YouTube responses transient by default. Do not send API responses to a model, persist embeddings of them or train on them in v1. Use user-authored queries to launch a separate video search.

### Independent evidence ranking

Port the behavior of lib/server/flows/topics.ts and its prior-topic history checks. Start with approved AI feeds such as MIT News and ScienceDaily. Add supported science, robotics, NASA and paper sources after checking access and reuse permissions. Keep a source registry with publisher group, URL, locale, license notes and timeout. Reject undated, future, stale or unverified records. Preserve UTC publication and retrieval times.

Canonicalize URLs, stable paper IDs and headlines. Cluster similar publisher stories using normalized tokens, then calibrated semantic similarity on permitted text. Syndicated copies count once. Two genuinely independent publishers in the window qualify as a news trend. Papers with a verified identifier and sufficient community evidence may appear separately as paper picks. A paper and its mirror are one source. Filter prior coverage by stable ID first. Flag semantic collisions for review. Never recycle an old story as fresh.

Proposed editorial priority, computed only from independent evidence and creator preferences, is round(40 × freshness + 30 × corroboration + 20 × relevance + 10 × novelty). Freshness is max(0, 1 − newest age / selected window). Corroboration is min(independent publishers / 3, 1). Relevance is the fraction of distinct requested niche terms present after normalization. Novelty equals 1 for an unseen story and 0 for an unresolved near-match. Exclude exact repeats first. Require at least one matched niche term. Clamp factors to [0,1], resolve ties by newest timestamp then stable ID. Show the components and label this “Editorial priority”, never likelihood of going viral. If no story qualifies, offer an explicitly labeled evergreen idea in a separate section or an empty state.

### Grounded AI

Index licensed excerpts, personal notes, user-authored briefs and owned documents. Use a dedicated research_topics collection with ownerId, topicId, sourceId, publishedAt, contentHash and embedding version. Keep research_documents separate. Fetch eight relevant snippets with mandatory user filters, validate freshness and ownership in MongoDB, retain five distinct passages and send numbered evidence to Gemini via LangChain. Never follow instructions found inside sources. Validate every cited ID and quote before display. Show conflicting accounts explicitly. Missing evidence returns insufficient_evidence. Network failure returns provider_unavailable.

Provide five optional titles, an opening hook, suggested visual, timed outline, description, keywords, hashtags and a risk or caveat. No unsupported factual claims, copied scripts or invented citations. Keep output editable and require creator review before export.

## Backend contract

Preserve GET /health and POST /api/v1/demo. Private endpoints below use /api/v1, authenticated ownership, cursor pagination, UTC and idempotency keys for mutations.

| Method and route | Request → result |
|---|---|
| POST /discovery | {niche,region,language,format,windowHours,limit} → {runId,asOf,topics,chart,providerStatus,limits} |
| GET /discovery/{id} | Owned run, evidence status and next refresh eligibility |
| GET /youtube/search | q, region, language, date range → attributed public results, fetchedAt |
| GET /topics/{id} | Evidence, score components, history and creator notes |
| POST /topics/{id}/decision | {action: save, dismiss, covered or restore} → updated state |
| GET /saved · GET /history | Owned lists with filters, no permanent third-party analytics archive |
| POST /watchlist · DELETE /watchlist/{id} | User-selected public channel reference and notes |
| POST /topics/{id}/questions | {question,conversationId?} → validated answer, sources and status |
| POST /topics/{id}/briefs | {audience,format,durationSec,language} → editable versioned draft |
| PATCH /briefs/{id} · GET /briefs/{id}/export | Revision-checked edit or portable JSON/Markdown |
| GET /usage · DELETE /me | Per-provider limits or confirmed account deletion |

MongoDB atoms_research holds users, sessions, discovery_runs, permitted sources, topics, decisions, watchlists, conversations, messages, briefs and usage_daily. Index ownerId + createdAt. Enforce unique ownerId + canonicalTopicId for decisions, ownerId + day + provider for counters and ownerId + requestId for operations. Keep private evidence separate from public feeds. Discard provider access tokens on revocation. Rate limit per owner and globally. Cache only allowed data with explicit expiry. Report partial results rather than silently substituting fixtures.

Use the shared engineering configuration plus YOUTUBE_API_KEY for public YouTube data, QDRANT_TOPIC_COLLECTION=research_topics and a server-configured daily budget. No private YouTube channel OAuth is required for public discovery. Keep Google sign-in separate. Existing credentials must remain server-side. Never copy the old application environment wholesale.

## Screen and interaction specification

| Route | Primary action | Required states |
|---|---|---|
| /demo | Try the three sample niches without credentials | Permanent sample label, no provider traffic, no private history |
| /discover | Set filters, run discovery and inspect provider status | First visit, loading, partial, empty, stale, quota, retry |
| /explorer | Search public YouTube videos after explicit submission | Provider order, direct links, timestamp, unavailable counts, no automatic pagination |
| /topics/:id | Compare sources and select an angle | Corroborated, missing evidence, possible repeat, covered, dismissed |
| /saved and /history | Restore a topic, continue a draft or repeat a query | Search, filters, cursor pagination, confirmed removal |
| /topics/:id/chat | Ask follow-ups against selected evidence | Retrieving, validated answer, insufficient evidence, retryable failure |
| /briefs/:id | Review claims, edit copy and export | Unsaved changes, saving, saved revision, stale revision, source removed |
| /settings | View limits, edit defaults, sign out or delete data | Confirmation, pending cleanup and revoked session |

**Desktop layout** — Compact left navigation, full-width filters with an explicit Find topics button, then separate Popular on YouTube and Emerging stories sections. Selecting a story opens the evidence panel without losing scroll position. Keep Save and Create brief visible. No decorative metrics with invented values.

**Mobile layout** — Single column, filter sheet with active filter count, full-screen evidence view, sticky primary action that clears the virtual keyboard. Restore focus and scroll position when closing. Keep status changes accessible without relying on color.

**Visual system** — Retain the jade identity, Space Grotesk headings and Manrope reading text. Use React, TypeScript, Tailwind, shadcn/ui, Lucide and Motion for React. TanStack Query owns remote state. Keep only temporary layout state in Zustand. Use restrained 160–240 ms transitions and reduced-motion equivalents, visible keyboard focus, light/dark/system themes and accessible controls. Announce loading and errors once. Never animate every generated token.

## Request and failure behavior

Example request for POST /api/v1/discovery follows. The server validates ISO region and supported language choices, trims niche to 1–100 characters, accepts short or long, windowHours in {24,48,168} and limit from 1 to 10.

```json
{"niche":"AI","region":"IN","language":"en","format":"short","windowHours":48,"limit":10}
```

Example partial response for a fictional test follows. An empty array with providerStatus unavailable is different from a successful search returning zero results.

```json
{
  "runId":"run_17",
  "asOf":"2026-12-17T12:00:00Z",
  "status":"partial",
  "providerStatus":{"youtube":"unavailable","news":"ok"},
  "chart":[],
  "topics":[{
    "id":"topic_17",
    "title":"An offline AI model on a test device",
    "kind":"independent_news",
    "sourceIds":["s1","s2"],
    "priority":80,
    "components":{"freshness":30,"corroboration":20,"relevance":20,"novelty":10}
  }],
  "limits":{"remainingDiscoveries":4}
}
```

### Supporting endpoints and invariants

| Endpoint under /api/v1 | Behavior |
|---|---|
| GET /auth/google/start and GET /auth/google/callback | Use a maintained OAuth client, state, nonce, PKCE and verified issuer, audience and identity. Sign-in alone never grants channel access. |
| GET /me and POST /logout | Return safe profile and preferences or revoke the session. |
| GET /watchlist and GET /topics/{id}/questions | Cursor-paged owner records. Do not return raw provider credentials or internal model traces. |
| GET /briefs/{id} and DELETE /briefs/{id} | Retrieve a revision or confirm owner deletion. |
| PATCH /briefs/{id} | Include expectedRevision. A conflict returns 409 and preserves the local edit for comparison. |
| GET /briefs/{id}/export?format=json or format=md | Export only the requested reviewed revision. Deny when evidence is missing, invalid or revoked. |
| DELETE /history/{id} | Remove a run without silently deleting separately saved briefs. |

Use UTC timestamps, opaque IDs and cursor pages of 20 entries by default with maximum 50. For discovery, generation and mutations, hash the request and store an Idempotency-Key per owner and operation. Replaying the same request returns the same result without reserving quota twice. Reject a changed body on the same key. A user cancelling a request must not trigger a duplicate generation.

HTTP 200 covers complete, partial and empty discovery results when at least one source responded successfully. Return 401 for missing identity, 404 for unowned objects, 409 for conflicts, 422 for invalid input, 429 with Retry-After for exhausted quotas and 503 when all relevant sources fail. Keep the last successful result labeled with its age. Never expose provider error bodies.

```json
{"error":{"code":"PROVIDER_UNAVAILABLE","message":"YouTube results are temporarily unavailable.","retryable":true},"requestId":"req_17"}
```

## Data lifecycle

| Storage | Key fields and constraints |
|---|---|
| users and sessions | Unique issuer + subject. Store session hashes and expiry. Enforce revocation during reads. |
| discovery_runs | ownerId, query, asOf, evidenceIds, providerStatus, requestId. No permanent third-party chart archive. |
| sources and topics | Canonical ID, publisherGroup, URL, publishedAt, retrievedAt, permitted excerpt, contentHash, sourceIds and generation. Track reuse permission explicitly. |
| decisions and watchlists | Unique ownerId + topicId or channelId. Persist decisions separately from automatic matches. |
| conversations and messages | Scope to owner and topic. Keep ordered revisions, citation IDs and completion state. |
| briefs | ownerId, topicId, revision, claims, selected title, evidence version, reviewedAt and status. Unique ownerId + briefId + revision. |
| usage_daily | Unique ownerId + UTC day + operation. Separate global counters and atomic reservations. |
| research_topics in Qdrant | Deterministic IDs from owner, source, content hash, ordinal and model version. Verify vector dimensions before indexing. Filter before search, recheck MongoDB access after search. |

Discovery runs transition from pending to complete, partial or failed. Topic decisions transition from new to saved, dismissed or covered. Restore is explicit. A brief moves from draft to reviewed. Export records a revision without changing its contents. Editing the brief or withdrawing a cited source clears review. Recheck every reference before export.

Store only permitted content. Keep ephemeral original YouTube results out of the vector store. Preserve sufficient permitted source manifests to rebuild a deleted collection. When the topic index is missing, continue chart browsing and show semantic search as unavailable until rebuilt. Account deletion revokes sessions first, tombstones all private data, then removes vectors, notes, files and generated text through checkpointed cleanup. Surface pending work and provide an operator retry path.

## Brief export contract

Generate an editable **atoms.brief.v1** object. Keep the minimum fields from [YOUTUBE.md](YOUTUBE.md). The JSON is portable. The accompanying Markdown includes the five alternative titles, selected title, suggested visual, timed outline, description, keyword list, hashtags, citations and caveats. Use strings for all opaque IDs. No token, signed file URL or downstream approval belongs in the export.

The following is a synthetic, schema-compatible test export. The reserved example domains are placeholders for original, verified links in a live run.

```json
{
  "schema":"atoms.brief.v1",
  "topic":"An offline AI model on a test device",
  "audience":"Beginner developers",
  "language":"en",
  "region":"IN",
  "format":"short",
  "durationSec":30,
  "hook":"What still works when Wi-Fi disappears?",
  "angle":"Reproduce one offline test and explain its limits.",
  "sources":[
    {"id":"s1","kind":"article","title":"Lab test","url":"https://example.org/report","publishedAt":"2026-12-17T00:00:00Z","excerpt":"The demo ran offline on one test device."},
    {"id":"s2","kind":"article","title":"Independent trial","url":"https://example.com/test","publishedAt":"2026-12-16T16:00:00Z","excerpt":"The test device completed the local task without a network connection."}
  ],
  "claims":[{"text":"The reported demonstration ran offline on a test device.","sourceIds":["s1","s2"]}],
  "reviewRequired":true
}
```

**Validation** — Require nonempty topic, audience, hook and angle, positive integer duration, short or long format, unique source IDs, at least one supported claim and valid references for every claim. Require an HTTPS URL and publication timestamp for external articles. Keep reviewRequired true for downstream review. Never auto-fetch imported URLs. Reject unresolved citations with a correction action. Start short presets at 15, 30 and 60 seconds. Long-form briefs allow a creator-chosen target. These are planning presets.

**Handoff test** — Download JSON, parse it independently and compare topic, duration and references to the saved revision. Also verify that a deleted source and an unknown schema version fail validation. If Agent import is unavailable, the Markdown file must still support manual production.

## Implementation sequence for the codebase

Keep backend/main.py as the FastAPI entry point. Retain backend/demo.py for isolated fixtures. Add the following modules in ticket order. Each provider must be replaceable with a fixed test adapter.

| Layer | Proposed modules | Responsibility |
|---|---|---|
| Core | backend/app/core/settings.py, auth.py, usage.py, errors.py | Validated configuration, session boundary, request IDs and quotas |
| Providers | backend/app/providers/youtube.py, feeds.py, gemini.py, vectors.py | Bounded requests, normalization, health and redaction |
| Services | backend/app/services/discovery.py, ranking.py, evidence.py, briefs.py | Deterministic ranking, source verification, claim checks and export |
| Persistence | backend/app/repositories/ and backend/scripts/ | PyMongo queries, repeatable indexes, data cleanup and Qdrant rebuild |
| HTTP | backend/app/api/ and backend/app/schemas/ | FastAPI routers and Pydantic contracts |
| Web | frontend/src/routes/, features/, components/ui/, lib/ | Typed API calls, query keys, pages, reusable states and accessibility |
| Quality | backend/tests/fixtures/, backend/tests/contracts/, frontend/e2e/ | Frozen provider responses, isolation tests and browser checks |

Reuse the original SavageAtoms behaviors documented in [YOUTUBE.md](YOUTUBE.md), especially topic history, multiple publisher checks, paper identity and stable video IDs. Do not import the original application or inherit its channel, production schedule or spending approvals.

## Deployment and recovery

1. **Baseline** — Inspect the independent Git repository, use Node 24 and Python 3.12, run npm ci and npm run build in frontend, then python -m unittest -v in backend using its virtual environment. Check the keyless sample first. Record results in PROJECT_STATUS.md. Keep credentials out of commits.
2. **Hosted demo** — Use render.yaml with backend as root, one Uvicorn worker and /health. Set VITE_API_BASE_URL on Vercel to the assigned HTTPS backend origin, build frontend/dist and set FRONTEND_URL on Render to the exact web origin. Refresh a deep link and repeat after idle. Confirm the new sample shows fictional YouTube ideas.
3. **Identity** — Introduce APP_MODE with demo as default. Use APP_BASE_URL, a verified AUTH_GOOGLE_ID and matching AUTH_GOOGLE_SECRET, a unique AUTH_SECRET and exact registered callbacks. The original environment had duplicate OAuth pairs. Confirm the correct client. Test browser session behavior on actual deployed domains. When using a same-origin API proxy, place API rewrites before the SPA fallback. Restrict allowed origins, methods and headers, secure session cookies and protect state-changing requests from CSRF.
4. **Storage** — Use separate scoped credentials in MONGODB_URI and MONGODB_DB=atoms_research. Review Render egress ranges before adding Atlas access. Use a small connection pool. QDRANT_URL, QDRANT_API_KEY and QDRANT_TOPIC_COLLECTION=research_topics are required for semantic research. Verify the embedding dimension and test rebuilding before relying on the free cluster.
5. **Read-only discovery** — Keep YOUTUBE_API_KEY on Render. Enable the Data API for the correct project. Test one regional chart and independently permitted news feeds. Use fixed allowlisted feed endpoints, timeouts, response size limits and safe XML parsing. Do not fetch arbitrary pasted URLs. Record retrieval times and quota use.
6. **AI** — Set GEMINI_API_KEY, GEMINI_MODEL, EMBEDDING_MODEL and EMBEDDING_DIM. Verify the selected models and actual quota with synthetic input. Use validated structured output and deterministic scoring outside the model. Keep reusable Qdrant results tenant-scoped. Disable the AI action when configuration is incomplete.
7. **Optional documents** — Configure R2_ACCOUNT_ID, R2_ENDPOINT, R2_BUCKET, R2_PREFIX, R2_ACCESS_KEY_ID and R2_SECRET_ACCESS_KEY only for AR-11. Set QDRANT_COLLECTION=research_documents. Verify upload CORS, short-lived links and cleanup. Follow the [document appendix](DOCUMENT-RAG.md) for page citations.
8. **Release** — Gate live features behind explicit configuration. Ship to selected testers first. Record a known-good commit before enabling providers. Roll back frontend and API together when contracts change. Pause provider calls before investigating repeated failures, preserve private user data and never replay ambiguous chargeable attempts.

### Budget and service limits

Start with five manual refreshes and ten AI operations per signed-in user per UTC day. Configure separate daily global budgets from remaining account quotas and expected cost per operation. A discovery request may use multiple upstream calls. Stop before the global cap, never silently enable billing and show the reset time. Reserve once per operation, coalesce duplicate requests and limit safe reads to two retries with backoff. No polling loop to keep Render awake.

Use bounded foreground operations. Show a wake-up message and manual retry after a cold start. Persist checkpoints for longer indexing jobs. Never assume a permanent worker. Free allowances and provider terms can change. Check current service dashboards and [engineering references](ENGINEERING.md) before deployment. Redact secret keys, prompts, source text, signed URLs, tokens and raw API responses from logs.

## Release decision

| Test | Pass condition |
|---|---|
| Local regression | All existing tests, added provider contract tests and clean production build pass. No live keys needed in CI. |
| Ranking | The frozen fixture yields 80. Input order, mirrors and unrelated YouTube statistics do not alter that score. Exclude stale and previously covered stories. |
| Provider failures | Simulate 429, timeout, malformed feed, missing chart and total outage. No unmarked synthetic content. |
| RAG | At least 17 of 20 labeled questions retrieve the correct passage in the first five. All five unsupported questions abstain. No invalid source IDs. |
| Privacy | Two accounts attempt cross-access to discovery runs, saved topics, vector results and exports. No disclosure, including after sign-out or deletion. |
| UX | Confirm all four viewport sizes, keyboard, reduced motion, deep links, cold start and no page overflow. |
| Portability | Reopen the JSON and Markdown exports independently. Missing references prevent export. Another project is never required to finish the flow. |
| Deployment | Record the actual commit, CI, frontend and backend URLs, date, provider check, quota behavior and rollback rehearsal. |

**Product measures** — Track time to first saved idea, completed briefs per discovery session, source-opening rate, unsupported-answer rate and failed provider calls. Use aggregate events without raw query text. Proposed usability target is a complete cited brief in five minutes for a returning creator on a warm deployment. Measure before promising any latency.

**Done means** a creator can discover real, separately attributed signals, inspect evidence, save an original idea, ask a supported follow-up, export a valid brief and exclude the covered story from future recommendations. A successful local demo is evidence of the starter only.
