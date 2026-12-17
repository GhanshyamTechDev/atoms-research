# Atoms Research · YouTube topic discovery and research assistant

**PRD v3.0 · First product in the YouTube creator suite**

A creator should be able to answer “What should I cover on YouTube today, why now, and what original angle can I take?” The home screen opens topic discovery. PDF chat is an optional research tool. This PRD supersedes the document-first v2 priorities. See [Engineering](ENGINEERING.md) for deployment and [Creator handoff](YOUTUBE.md) for cross-project examples.

## Outcome and boundaries

The first release helps a creator discover, verify, shortlist and brief an idea for a YouTube Short or a longer video. A trend in current reporting, a popular YouTube video and an AI suggestion are three different things. Label each result at its source. Never invent popularity, claim guaranteed views, infer a regional trend from language alone or imply that a public search samples all YouTube uploads.

**Starter** · The sample uses synthetic fixtures. It filters examples by niche, checks freshness and independent publisher counts, removes previous topics and offers a hook. It still accepts the old embeddings question for regression coverage. All live providers and authenticated persistence are planned features. Record actual evidence in PROJECT_STATUS.md.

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

## UX and release tests

Preserve the jade theme and Motion transitions. Use an accessible filter bar, separate evidence and video sections, mobile filter sheet, compact saved list and keyboard-operable source drawer. Test at 360, 390, 768 and 1440 px, reduced motion, slow API, expired quota, partial outages and genuinely empty results.

- Freeze time and supply a 12-hour story from two independent publishers, a syndicated copy, a 49-hour story and a covered topic. At 48 hours only the first qualifies. With full relevance and novelty its priority is 80. Verify one publisher, one paper mirror and future dates cannot qualify.
- Empty news with a valid regional chart must display the chart independently. Failed YouTube requests must never convert news into a YouTube trend. Test hidden counts, duplicate video IDs and 429 handling.
- Evaluate 20 answerable and five unsupported questions. Target 17/20 correct passages in the top five, 5/5 abstentions, zero fabricated references and zero cross-owner access.
- Generate and reopen a brief, remove one source, verify the missing citation is flagged and recheck import in the video planner. Test a fresh account with no connected channel.
- Verify no live paid operation on the demo path. Document actual deployed URLs, test evidence and unresolved limitations.

### Supporting document workspace

After the creator workflow passes, add private text PDF and TXT uploads through signed R2 links, checkpoints, page-aware extraction, deterministic Qdrant upserts and an evidence viewer. Keep the original page-citation fixture, recovery tests and ownership checks in [the document appendix](DOCUMENT-RAG.md). Its previous milestone order is historical. The tickets above govern delivery.
