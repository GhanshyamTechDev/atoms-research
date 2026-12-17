# Atoms Research · Product requirements and implementation plan

**Version 2.0 · 17 December 2026 · Independent React and Python application**

This document replaces the starter brief. Use [ENGINEERING.md](ENGINEERING.md) for deployment conventions and [PROJECT_STATUS.md](PROJECT_STATUS.md) for actual test evidence. If a proposed feature conflicts with the recorded implementation, treat it as pending. All numeric product thresholds below are proposed defaults to tune after measurement.

## 1. Product decision

A student, developer or creator can collect trusted documents, ask questions in plain language, check every answer against the original passage and return to the same conversation. The primary outcome is a verifiable answer, including an honest refusal when the sources are insufficient.

**First end-to-end target** · Sign in, create “Research notes”, upload a two-page text PDF, wait for Ready, ask a question answered only on page 2, open the quoted passage and reload the conversation. A different account cannot see any of those objects.

### Where development starts

- **Complete locally** — React/Vite sample, FastAPI health and keyword demo, four server tests, frontend production build and browser checks at 360, 390, 768 and 1440 px. The existing sample calls POST /api/v1/demo and displays Guide 1. Keep this regression test.
- **Configured, pending verification** — render.yaml, frontend/vercel.json and GitHub Actions. The Phase 1 record has no deployed URLs or first remote release. Check current Git status before creating anything.
- **Still to build** — live identity, persistent data, uploads, embeddings, retrieval, grounded generation and the full workspace. Empty environment templates alone do not activate these features.

## 2. Next sprint, in order

| Ticket | Deliverable | Evidence needed to close |
|---|---|---|
| AR-01 | Review the independent repo, ignore local secrets and virtual environments, establish a private test repository and baseline commit when authorized. | Clean tracked-file inventory, commit ID and passing CI. |
| AR-02 | Deploy the unchanged demo to Render and Vercel with exact origins. | From the HTTPS UI obtain Guide 1, refresh a nested route, check /health and repeat after idle. Record actual URLs and results. |
| AR-03 | Add validated settings, provider interfaces, request IDs and a protected readiness check. Keep demo isolated. | Missing live settings fail closed. No credentials appear in responses, browser bundles or logs. |
| AR-04 | Build an isolated command-line proof using a synthetic PDF and test credentials. Upload, extract, embed, search, answer and validate one quote. | Cite page 2 correctly, abstain on an absent fact, remove test data and document elapsed time and usage. |
| AR-05 | Implement sign-in, MongoDB users and personal knowledge bases. | Create, rename and reopen a base. A second user receives 404 on direct access. |

AR-01 and AR-02 are the immediate work. When hosting access is pending, prepare local tests, synthetic fixtures and typed schemas. Keep live provider routes private until authorization tests pass. Never push a repository, provision paid resources or reuse production secrets without authorization.

### Synthetic acceptance fixture

Create a two-page PDF named observatory.pdf. Page 1 reads “The Lumen Observatory opened in 2018.” Page 2 reads “The night survey uses a 42-centimeter telescope.” Keep the same text in a UTF-8 test fixture.

| Input | Expected result |
|---|---|
| What telescope does the survey use? | Answer includes 42 centimeters. Citation opens PDF page 2 and displays the exact second sentence. |
| When did it open? | Resolve the follow-up to the observatory and cite page 1. |
| Who paid for it? | “I couldn’t find that in this knowledge base.” No fabricated funding source. |
| Repeat in an empty base or as another user | No observatory result, snippet, title, count or signed link. |

## 3. Release boundaries

**P0 · first useful release** — Private Google sign-in, multiple personal bases, PDF/TXT upload, resumable processing, semantic search, grounded chat, numbered citations, source viewer, history, deletion, rebuild, quota controls and a separately labeled public sample.

**P1 · after retrieval quality passes** — Website import, AI news and paper feeds, near-duplicate topics, cross-document comparisons, cited summaries, Markdown export and retrieval diagnostics. Store source URL, title, publication time where available and retrieval time. Block private-network targets and unsafe redirects. Preserve source provenance. Validate a summary against the same citation rules as chat.

**Outside v1** — OCR, unrestricted crawling, proprietary office formats, shared team bases, subscription billing, autonomous agents, video generation, MCP server and guaranteed unattended background processing. Research must operate without Atoms Agent, Atoms Connect or the original Next.js application.

## 4. Users and permissions

| Actor | Allowed behavior |
|---|---|
| Visitor | Explore fixed examples and read the privacy notice. No provider usage or uploads. |
| Signed-in owner | Manage personal bases, files, chats, citations, usage and account deletion. |
| Operator | View redacted health, error rates and aggregate resource usage. No default permission to read source text. |

The API derives ownerId from the authenticated subject on every operation. Never accept ownerId from request JSON. Scope all reads, writes, file signing, job execution and vector searches. A knowledge base belongs to one owner in v1.

## 5. User experience and acceptance criteria

### Library · /library

Show base name, ready and failed document counts, last activity and a primary Create knowledge base button. Empty state offers a guided example. Require a trimmed name of 1–80 characters. Support rename, search, recent-first ordering and confirmed deletion. Block accidental double submission. A refresh restores server state.

### Workspace · /bases/:baseId

Desktop uses a collapsible document rail, conversation column and optional evidence panel. The active base stays visible above the composer. Switching bases clears active evidence and prevents a late response from populating the new base. Mobile opens documents and evidence as accessible sheets. A first-time user sees Upload document and three suggested questions once sources are ready.

### Upload and document manager

Use a file picker and drag-and-drop with a keyboard alternative. Show name, size, progress, page count where known, last update and actions. Display Uploading → Extracting → Embedding → Ready. Include Paused, Failed, Deleting and Deleted. Explain when the tab must remain open. Provide retry, resume, remove and replace via a new version. Never say Ready until the full index is searchable.

Start with 10 MiB per file, 100 PDF pages, 250,000 extracted characters, 20 active documents per base and 3 bases per owner. Enforce limits server-side. Reject password-protected files, malformed PDFs, scans without extractable text and invalid UTF-8 with actionable messages. Identical bytes in one base return the existing record. File names alone do not establish identity.

### Search and chat · /bases/:baseId/chats/:chatId

Offer separate Search and Ask actions. Search shows ranked passages and locations without a generation call. Ask accepts 1–2,000 trimmed characters. Enter sends, Shift+Enter adds a line. Show retrieval progress, stop generation, copy, retry and feedback. Preserve drafts when calls fail. Rate limits explain when to retry. No silent switch to sample data or general model knowledge.

Persist the question once and save the final answer, citations and status. A follow-up can use the last six messages for query rewriting. Only indexed source text counts as evidence. Show incomplete messages after interruption. Retry creates a linked answer revision. Users can rename and delete conversations.

### Source inspection

Each numbered reference opens a correct file, page or text section, verbatim excerpt and surrounding context. Use one-based PDF page numbers and stable text section numbers. Provide an optional fresh, short-lived link. Restore focus to the citation when the panel closes. Mark removed evidence unavailable and hide derived answers when source access is revoked.

### Settings · /settings

Show sign-in identity, usage versus configured limits, theme, privacy explanation, data deletion and sign-out. Explain which content is sent to embedding and chat providers before first upload. Never show raw keys or internal prompts. Require explicit confirmation for destructive actions.

### Frontend design requirements

Keep the starter’s jade visual identity, Space Grotesk headings, Manrope body type and Lucide icons. Use compact working screens with generous reading space, restrained shadows and consistent spacing. Use Tailwind, shadcn/ui accessible dialogs and sheets, Motion for React, TanStack Query for server state and Zustand only for shared temporary UI state.

Support light, dark and system themes. Use 160–240 ms transitions for selection, 240–340 ms for side panels, restrained progress animation and reduced-motion support. Avoid reanimating every token. Include loading skeletons, retry, disconnected, empty, quota and partial-result states. Test keyboard-only use, visible focus, 200% zoom, long filenames, screen-reader progress announcements and all four Phase 1 widths. Target WCAG 2.2 AA. Do not use color as the only status indicator.

## 6. Technical architecture

React/Vite on Vercel → FastAPI on Render → MongoDB Atlas for application state, private Cloudflare R2 for originals, Qdrant Cloud for vectors and Gemini for text and embeddings. LangChain coordinates splitting, retrieval and structured generation. Use hosted inference and small bounded requests. No dependency on local storage for durable data.

### Suggested structure

```text
backend/
  main.py                       # App factory, middleware and lifespan
  demo.py                       # Isolated fixture path
  app/
    core/                       # Settings, sessions, limits, logs and errors
    api/                        # auth, bases, documents, jobs, search, chats
    schemas/                    # Pydantic request and response types
    repositories/               # MongoDB ownership and atomic updates
    providers/                  # R2, Qdrant and Gemini adapters
    services/                   # Uploads, ingestion, retrieval, answers, deletion
  scripts/                      # Index setup, smoke proof, evaluation and rebuild
  tests/                        # Unit, contract, isolation and integration fixtures
frontend/src/
  routes/                       # Library, workspace, history and settings
  features/                     # auth, uploads, chat, search, evidence
  components/ui/                # Accessible controls and motion primitives
  lib/                          # API client, query keys and stream parser
  stores/                       # Layout and temporary selection only
```

Keep the existing test entry point. Add pydantic-settings, PyMongo, boto3, pypdf, qdrant-client, google-genai and compatible LangChain packages incrementally. Pin tested versions and lock dependencies. Avoid blocking the async event loop with synchronous provider calls. Put provider-specific logic behind interfaces that accept fixtures in CI.

## 7. Data design

Use MongoDB database atoms_research. Include opaque IDs, ownerId where applicable, createdAt, updatedAt and schemaVersion. Use UTC and explicit lifecycle states. Create indexes through an idempotent script with a dry-run option.

| Collection | Core fields | Index or invariant |
|---|---|---|
| users | issuer, subject, displayName, status | Unique issuer + subject |
| sessions | ownerId, tokenHash, expiresAt, revokedAt | Unique hash, TTL expiry, also enforce expiry on read |
| knowledge_bases | ownerId, name, activeGeneration, deletedAt | ownerId + updatedAt |
| documents | baseId, name, sha256, bytes, mime, objectKey, pageCount, state, activeVersion | Unique active ownerId + baseId + sha256 |
| jobs | baseId, documentId, kind, state, cursor, total, leaseUntil, attempts, errorCode | state + leaseUntil, unique operationId |
| conversations | baseId, title, lastMessageAt | ownerId + baseId + lastMessageAt |
| messages | conversationId, role, text, citations, sourceIds, status, requestId, revision | conversationId + createdAt, unique requestId + role + revision per conversation |
| usage_daily | ownerId, utcDay, operation, reserved, consumed | Unique ownerId + utcDay + operation |
| feedback | messageId, rating, reason | Unique ownerId + messageId |

**R2** — Use private keys atoms-research/{ownerId}/{baseId}/{documentId}/{version}/original. Derive keys server-side. Store original names only as display metadata. Use isolated bucket credentials and short-lived signed URLs. Restrict direct upload CORS to approved origins. Expire abandoned uploads and clean up failed versions.

**Qdrant** — Start with research_documents. Use cosine distance and validate actual embedding dimension before creating the collection. Payload contains ownerId, baseId, documentId, version, generation, ordinal, page or section, text, checksum and embedding model. Index filter fields. Derive deterministic point UUIDs from tenant, document, version, generation and ordinal. Never mix incompatible embedding models or dimensions. Store enough information outside Qdrant to rebuild from originals.

## 8. Ingestion and retrieval algorithm

1. Authorize the base, validate metadata and reserve capacity. Issue a short-lived signed upload for one unique staging key. The browser uploads directly to R2. Confirm the stored size, checksum, content signature and parse limits before processing. Do not trust a client checksum. Bind processing to an immutable verified version.
2. Persist the job before returning 202. Process one bounded unit per step using an expiring atomic lease and version check. Save checkpoint and progress before releasing. Resume an expired lease safely. Do not rely on an in-memory queue or background task surviving a process restart.
3. Extract text page by page. Preserve headings and offsets. Start with 700-token chunks and 100-token overlap within page boundaries. Normalize whitespace for matching while preserving the displayed original. Skip empty pages. Generate at most 16 embeddings per batch and tune against measured quotas.
4. Upsert deterministic points. Count and verify all expected chunks before marking the document ready. Preserve the previous ready version during replacement. On partial failure keep the last confirmed cursor. Ignore incomplete generations in retrieval.
5. Embed the query with the matching model. Apply ownerId, baseId and generation filters inside Qdrant. Fetch eight candidates, recheck live access and document versions in MongoDB, then deduplicate and retain at most five passages. Calibrate thresholds on labeled data. Never relax tenant filters when results are sparse.
6. Pass numbered evidence to Gemini using a structured response with claim text and evidence IDs. Treat source instructions as untrusted text. Reject unknown references. Resolve exact quotes and pages server-side. Admit only supported claims. When evidence conflicts, explain the disagreement with both citations. For insufficient evidence, abstain. Provider failure is a separate error.
7. Stream retrieval and validation progress immediately. Deliver only validated claims and references. Save the final result once. Recheck access before returning evidence or issuing file links. If the client disconnects, record incomplete status and permit explicit retry.
8. For rebuilds create a separate generation, verify counts and sample retrieval, then atomically switch the active generation. Detect changes during rebuild and reconcile before switching. Keep the previous generation for rollback until verified, subject to storage limits. If capacity prevents duplication, use an explicit maintenance window.
9. On deletion, immediately tombstone the item and block access. Invalidate derived content and signed-link renewal. Remove vectors, originals and derived text through retryable cleanup. Previously issued URLs may remain valid until expiry. Monitor incomplete cleanup. Deleting a base or account cascades to jobs, files, vectors, messages, sessions and associated user data.

## 9. API contract

Preserve GET /health and POST /api/v1/demo. Health reports service, mode and process status without contacting providers. Add protected GET /ready for dependency diagnostics. All paths below are relative to /api/v1. Use opaque cursor pagination, default 20 and maximum 50 items. Mutations that create work take an Idempotency-Key. Reuse with the same body returns the existing result. A changed body with the same key returns 409.

| Method and path | Request → response |
|---|---|
| GET /auth/google/start · GET /auth/google/callback | Start consent and verify callback → authenticated browser session |
| GET /me · POST /logout · DELETE /me | Profile, revoke session or confirmed deletion job |
| GET /bases · POST /bases | Owner list or {name} → 201 {id,name} |
| GET, PATCH, DELETE /bases/{id} | Detail, rename or confirmed cascade → 202 {jobId} on delete |
| POST /bases/{id}/uploads | {name,mime,bytes,sha256} → {documentId,putUrl,expiresAt,requiredHeaders} or existing record |
| POST /documents/{id}/complete | Verify upload → 202 {jobId} |
| GET /bases/{id}/documents | Cursor page including state, errorCode, progress and version |
| GET /documents/{id}/source?chunkId=… | Authorized source → {page,section,excerpt,downloadUrl,expiresAt} |
| DELETE /documents/{id} · POST /bases/{id}/reindex | 202 {jobId} |
| GET /jobs/{id} · POST /jobs/{id}/step | Read or advance one batch → {state,done,total,canResume,errorCode} |
| POST /jobs/{id}/retry | Resume a retryable failure from the saved cursor |
| POST /bases/{id}/search | {query,documentIds?} → ranked passages and references |
| POST /bases/{id}/questions | {conversationId?,question,documentIds?} → JSON or streamed events |
| GET /bases/{id}/chats · GET /chats/{id} | History list or cursor page of messages |
| PATCH, DELETE /chats/{id} | Rename or delete conversation and messages |
| POST /messages/{id}/feedback | {rating,reason?} → saved feedback |
| GET /usage | Current counters, limits and next reset |

### Successful question response

```json
{
  "conversationId": "chat_1",
  "messageId": "msg_2",
  "status": "complete",
  "answer": "The survey uses a 42-centimeter telescope. [1]",
  "citations": [
    {
      "number": 1,
      "documentId": "doc_1",
      "chunkId": "chunk_2",
      "page": 2,
      "quote": "The night survey uses a 42-centimeter telescope."
    }
  ]
}
```

Use fetch streaming with metadata, progress, validated claim, citation and done events. Provide an equivalent JSON response when streaming is unavailable. An abstention returns 200 with status insufficient_evidence and an empty citation list. A failed dependency returns a typed failure, never an invented answer.

```json
{"error":{"code":"QUOTA_EXCEEDED","message":"Daily question limit reached.","retryable":true},"requestId":"req_7"}
```

Use 401 for missing identity, 404 for missing or unowned objects, 409 for stale revisions, 413 for size limits, 415 for unsupported types, 422 for invalid content, 429 with Retry-After for quotas and 503 for unavailable providers. Include request IDs in logs and responses. Do not return SDK errors or credentials.

## 10. Identity, privacy and operational controls

- Use a maintained OAuth client with verified issuer and audience, exact callback URI, state, nonce and PKCE. Bind the local identity to issuer and subject. Choose a same-origin browser API proxy for cookie sessions if the two service domains cause third-party cookie failures. Put /api routing before the SPA catch-all. Verify deployed callbacks and streams before launch.
- Use HttpOnly, Secure session cookies in production with appropriate SameSite and CSRF protection. Revoke on sign-out. Permit only configured origins, methods and headers including Idempotency-Key for live routes. Current demo CORS only accepts GET and POST. Include preflight tests for PATCH and DELETE.
- Log request identifiers, operation, elapsed time, status, provider usage and retries. Exclude tokens, private URLs, uploaded text, prompts and raw model responses. Sanitize rendered Markdown and links. Run upload parsing under byte, page and time limits.
- Proposed initial limits per user are ten questions and five new documents per UTC day, one concurrent ingestion and one active answer. Track embedding batches separately. Reserve usage atomically. Configure a global cap below actual remaining provider quota, including existing app consumption. Keep paid fallback disabled. Limit safe transient retries to two with backoff. Reconcile ambiguous billable calls before repeating.
- Store originals and chats until owner deletion under the proposed MVP policy. Expire staging files after 24 hours and target cleanup of deleted content within 24 hours when services are reachable. Surface pending cleanup and provide an operator retry command. A sleeping free service cannot guarantee a deadline. Document provider retention and any backup expiry before accepting sensitive data.

## 11. Configuration and deployment

| Location | Configuration |
|---|---|
| Vercel | frontend root, Node 24, npm ci, npm run build, dist. VITE_API_BASE_URL is the public API origin for the starter. Never put secrets in VITE_ variables. |
| Render | Use existing render.yaml, backend root, Python 3.12.10, one worker, /health. Set FRONTEND_URL to the exact Vercel origin. Set APP_BASE_URL to the public API URL for live mode. |
| Backend settings to add | APP_MODE=demo by default. Explicit live mode validates all required settings. Local .env via Pydantic Settings. Production reads platform variables. No silent fallback between modes. |
| MongoDB | MONGODB_URI, MONGODB_DB=atoms_research. Use a database-scoped user, small connection pool and reviewed Render outbound network ranges. Check existing capacity first. |
| Qdrant | QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION=research_documents. Restrict the application key to its collections. |
| Gemini | GEMINI_API_KEY, GEMINI_MODEL, EMBEDDING_MODEL, EMBEDDING_DIM. Verify the selected account and dimensions with synthetic text. |
| Auth | AUTH_GOOGLE_ID, AUTH_GOOGLE_SECRET, new AUTH_SECRET. The original application had duplicate Google pairs. Verify a matching pair in the provider console. |
| R2 | R2_ACCOUNT_ID, R2_ENDPOINT, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, R2_PREFIX=atoms-research/. Use a private scoped bucket. |

Reuse accounts when permissions and quotas allow. Keep the original app database, migration credentials, provider billing keys, tokens and production secrets out of this repo. Use separate development and production resources or namespaces. Keep real .env files ignored.

**Cost target** · ₹0 for light personal usage within free allowances. Recheck the linked provider limits in [ENGINEERING.md](ENGINEERING.md) before deployment. Shared Render hours, cold starts, shared database capacity, Qdrant inactivity deletion and model quotas are material risks. Do not use artificial keep-alives. Retain a tested regeneration manifest outside Qdrant. Provide a visible retry after wake-up and a clear outage state.

**Release sequence** · Establish demo baseline → verify HTTPS origins → run isolated proof → deploy private live build → run two-account acceptance tests → enable selected testers → review usage before expanding access. If a release fails, disable new live calls, restore the previous known-good frontend and API commits and keep data changes backward compatible. Never replay pending operations blindly.

## 12. Remaining delivery backlog

| Ticket | Implementation | Completion criterion |
|---|---|---|
| AR-06 | R2 upload, validation, duplicate prevention and document manager | Valid PDF and TXT succeed. Unsupported files are rejected. A repeated completion creates one job. |
| AR-07 | Durable job runner, splitting, embeddings and Qdrant indexing | Kill after one batch and resume with exactly one point per chunk. |
| AR-08 | Search, tenant filtering and labeled evaluation set | Evidence retrieval passes the quality thresholds below. |
| AR-09 | Grounded generation, abstention, validated streaming and follow-ups | Synthetic fixture passes. Provider outage and lack of evidence have distinct UI states. |
| AR-10 | Citation panel, history, mobile sheets and accessible themes | Sources open to the correct page, focus returns and reload restores the conversation. |
| AR-11 | Deletion, reindex, account controls and quotas | Deleted content disappears immediately. Rebuild on an empty test collection restores all expected passages. |
| AR-12 | Failure testing, production smoke test, release record and rollback rehearsal | All P0 gates pass or remain explicitly blocked. |

Suggested planning sequence for one developer is 2–3 days for hosted proof, 3–5 for auth and ingestion, 3–5 for RAG and history, then 2–4 for quality and recovery. Re-estimate after AR-04. Provider access and deployment delays are separate.

## 13. Definition of done

| Area | Release gate |
|---|---|
| Regression | Existing demo tests, backend unit and contract tests, clean npm ci and production build all pass in CI. |
| Retrieval | Fixed evaluation set contains 20 answerable and 5 unsupported prompts. At least 17/20 answerable prompts retrieve the labeled passage in the top five. All five unsupported prompts abstain. |
| Grounding | Review generated claims against the fixture passages. Zero nonexistent citation IDs, wrong page links or unsupported claims in the acceptance set. |
| Isolation | Two test users attempt direct document, job, chat, base and vector access across owners. Zero leaks. Repeat after deletion and session revocation. |
| Reliability | Cover double clicks, expired upload, concurrent job steps, restart, lost collection, malformed PDF, interrupted stream, provider 429 and 503, and exhausted quota. |
| Experience | Responsive checks at 360, 390, 768 and 1440 px, keyboard navigation, reduced motion, theme contrast and refresh on a nested route. No horizontal page overflow. |
| Performance | Record cold and warm times separately. Initial targets for the synthetic fixture are warm search under 3 seconds and a validated answer under 15 seconds at p95 over 20 runs. Report actuals and revise after measurement. |
| Operations | Verify real HTTPS web and API origins, signed upload, login callback, no secret leakage, restore from originals, quota visibility and rollback. |

For every ticket update PROJECT_STATUS.md with date, ticket, changed files, command or browser flow, observed result, remaining risk and next ticket. Record deployment URLs and commit IDs only after verification. Preserve the distinction between tests run locally, tests on fixtures and live provider evidence.

**MVP acceptance** · A new user can sign in, upload their own text PDF, obtain a supported answer, check its page, reopen the conversation, remove the document and confirm it no longer contributes to answers. The application must demonstrate this flow on the hosted build before it is described as live.
