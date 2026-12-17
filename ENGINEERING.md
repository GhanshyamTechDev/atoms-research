# Engineering requirements and deployment runbook

Version 1 · Personal portfolio MVP · Applies independently to each repository. The shipped code implements the sample path only. All live integrations below are backlog items. Use the project PRD for feature priorities.

## Architecture and code ownership

React, TypeScript and Vite on Vercel → FastAPI on Render → private MongoDB Atlas, Qdrant Cloud, Gemini and optional R2. No dependency on the existing Next.js server or either sibling app. Keep one repository, one API origin, one web origin and one release history per project. No Neon, PostgreSQL, Celery, local model or persistent filesystem dependency.

| Existing starter | Add as features land |
|---|---|
| frontend/src/main.tsx, style.css | routes/, features/, components/ui/, lib/api.ts, hooks/, stores/ |
| backend/main.py, demo.py | app/api/, schemas/, services/, repositories/, providers/, settings.py |
| backend/test_demo.py | tests/unit/, tests/contracts/, tests/integration/, tests/fixtures/ |
| .github/workflows/ci.yml | Deployment smoke tests, accessibility and secret checks |

Use FastAPI routers and Pydantic validation. Select integrations through dependency injection. Add pydantic-settings, PyMongo, qdrant-client, google-genai and relevant framework packages in small, tested increments. Pin compatible releases and commit a resolved Python lock before live release. Use one small PyMongo connection pool per process. Never block the event loop with synchronous SDK calls. Add versioned, repeatable index creation scripts with a dry run. No production credentials in builds or forks.

## Frontend quality specification

- Use the starter's React, Tailwind, locally bundled Space Grotesk and Manrope, Lucide and [Motion for React](https://motion.dev/docs/react-installation). Add shadcn/ui primitives for dialogs, tabs, sheets and comboboxes. Use TanStack Query for server state and Zustand for ephemeral editor state. Keep tokens and source documents out of persistent frontend stores.
- Research uses jade, a topic dashboard and a citation drawer. Connect uses indigo, typed tool forms and a collapsible inspector. Agent uses burnt orange, an execution timeline and a React Flow canvas. Preserve the distinctive line artwork on empty states. Use compact headers on work screens.
- Use a 4 px spacing scale, 16 px body copy, 12–16 px panel radii and high-contrast buttons. Add light/dark/system themes in the live UI. Keep keyboard focus visible, restore focus after dialogs, use semantic labels and announce progress and failures. Aim for WCAG 2.2 AA. Avoid meaning conveyed only through color.
- Use 160–240 ms hover and selection feedback, 240–340 ms panel entrances and short staggered result reveals. Animate opacity and transforms. Honor reduced motion, remove decorative movement, avoid scroll hijacking and avoid remounting focused inputs.
- Test 360, 390, 768 and 1440 px widths, keyboard-only operation, 200% zoom, long labels, slow connections, empty, loading, partial, error, quota and reconnect states. No page-level horizontal overflow. Use a responsive sheet for inspectors. Never show fake analytics or silently substitute fixtures for a failed live call.

## Day one · deploy only the sample path

1. Extract one starter outside the existing Next.js repository. Create a separate Git repository. Confirm only blank credential templates are tracked. Run the local steps in README.md. Push to a personal GitHub repository when authorized.
2. Create a free [Render web service](https://render.com/docs/deploy-fastapi) with root backend, Python 3.12, build `pip install -r requirements.txt`, start `uvicorn main:app --host 0.0.0.0 --port $PORT`, health path /health. Record the assigned HTTPS origin. Use one worker. No live service keys are needed.
3. Import the same repo into [Vercel](https://vercel.com/docs/frameworks/frontend/vite). Select frontend as root, Node 24, Vite, npm ci, npm run build and dist. Use the package build script for native config loading. Set VITE_API_BASE_URL to the Render HTTPS origin without a trailing slash and redeploy. The included rewrite handles deep links.
4. Set FRONTEND_URL on Render to the exact Vercel origin without a path. Redeploy. The starter accepts one frontend origin. Use a separate test service or explicitly configured exact preview origin for previews. Do not open wildcard credentialed CORS.
5. Verify /health returns the expected service and demo mode. Open the page, submit the example, refresh a deep link and test after idle. Confirm no provider traffic. Record URLs, commit, date, device, observed result and rollback commit. Keep secrets out of screenshots.
6. Before building the rest, prove each expensive dependency in an isolated test environment. Research must verify a live regional YouTube chart separately from cited editorial evidence. Connect must initialize and call a remote MCP tool. Agent must recover a saved graph after restart. Block live rollout if the proof fails.

## Environment reuse plan

The local inventory confirmed variable presence only. Recheck actual account access, remaining quotas, provider terms and region before enabling live mode. Never copy the entire original environment.

| Service | Configuration and boundary |
|---|---|
| Google | AUTH_GOOGLE_ID and AUTH_GOOGLE_SECRET appear twice with different values in the original environment. Verify a matching web client in Google Console. Register [exact callback URLs](https://developers.google.com/identity/protocols/oauth2/web-server) for each environment. Generate distinct AUTH_SECRET values. |
| MongoDB | Reuse the Atlas account if capacity allows. Create a separate database and least-privilege user per app. Set MONGODB_URI and MONGODB_DB. Add [Render outbound ranges](https://render.com/docs/outbound-ip-addresses) to the [Atlas access list](https://www.mongodb.com/docs/atlas/security/ip-access-list/). Review impact on the existing project. Never copy migration credentials. |
| Qdrant | Create or connect a free cluster. Use QDRANT_URL, QDRANT_COLLECTION and [collection-restricted keys](https://qdrant.tech/documentation/cloud/authentication/) as QDRANT_API_KEY. Create indexes on ownerId and required filters. Never expose an admin key to an application. |
| Gemini | Verify GEMINI_API_KEY, GEMINI_MODEL, EMBEDDING_MODEL and EMBEDDING_DIM on permitted test data. Reject an incompatible vector dimension. Track shared quotas across all apps. |
| R2 | Reuse account and endpoint. Prefer private per-app buckets and scoped credentials. Set R2_ACCOUNT_ID, R2_ENDPOINT, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET and R2_PREFIX. Prefixes alone do not enforce access isolation. Configure exact upload origins and short signed links. |
| YouTube | Use YOUTUBE_API_KEY for allowed public reads. Use separate channel consent for private scopes. Generate a new YOUTUBE_TOKEN_ENCRYPTION_KEY per app and support key rotation. |
| Optional | HF_TOKEN, FAL_KEY and RESEND_API_KEY only where required. Paid operations default off. Do not reuse FAL_BILLING_KEY, VERCEL_OIDC_TOKEN, CRON_SECRET or worker credentials. ElevenLabs and OpenRouter are unnecessary. |

## Live API contract and safeguards

- Keep GET /health public, fast and independent of providers. Add protected /ready checks with sanitized status. Use GET /api/v1/auth/google/start, GET /api/v1/auth/google/callback, GET /api/v1/me and POST /api/v1/logout. Validate state, nonce, PKCE and identity tokens. Use a vetted OAuth library. Prefer a same-origin API proxy for browser sessions to avoid third-party cookie failures. Test actual deployed origins. Keep streaming and external MCP access compatible.
- Require authenticated ownership on every live request. Derive ownerId from the verified identity. Do not trust client owner fields. Apply owner filters before retrieval and recheck before returning files. Unique users by issuer + subject. Use short sessions, CSRF protection for cookie writes and revocation on sign-out.
- Use opaque IDs, UTC timestamps, cursor pagination and a request ID. Errors return `{"error":{"code":"QUOTA_EXCEEDED","message":"Try again later","retryable":true},"requestId":"…"}`. Map invalid input to 422, missing identity to 401, wrong owner to 404, stale state to 409, oversized upload to 413, quota to 429 with Retry-After, upstream outages to 503.
- Mutations require Idempotency-Key scoped by owner and operation. Reject reuse with a different body. Atomic counters, bounded deadlines, at most two backoff retries for safe reads and explicit handling of ambiguous writes. No hidden paid fallback. Proposed initial quota is ten live AI operations per user per day with a separate global ceiling set from available quota. Disable live AI until limits are configured.
- Log request ID, operation, duration, status, retry count and measured usage. Never log raw documents, secrets, grants, signed URLs or full provider bodies. Provide account deletion that cancels work and removes owned records, vectors, files and tokens. Test restore from sanitized backups before migrations.

## Free hosting and recovery

Target ₹0 for light personal demos. Limits change and may be shared with existing workloads. Check provider dashboards before release. [Vercel Hobby](https://vercel.com/legal/terms) is for personal or non-commercial use. [Render Free](https://render.com/docs/free) shares 750 running hours monthly per workspace, sleeps after 15 idle minutes and may take about a minute to wake. Show retry UI. Avoid artificial keep-alive traffic. No guarantee of continuous background processing.

[Atlas Free](https://www.mongodb.com/docs/atlas/reference/free-shared-limitations/) has 0.5 GB shared storage and 500 connections. Verify the existing cluster tier. [Qdrant Free](https://qdrant.tech/documentation/cloud/create-cluster/) has 1 GB RAM and 4 GB disk. An inactive cluster can suspend after one week and be deleted after four weeks. Retain originals and regeneration manifests. Test manual reactivation, fresh collection creation, batched reindex and count verification. Review [Gemini quotas and pricing](https://ai.google.dev/gemini-api/docs/pricing) before real data or paid use.

## Release decision

CI must pass backend tests and production frontend build. Add two-user authorization tests, typed API contract checks, real-browser desktop/mobile flows, restart recovery, simulated 429/503 and redaction checks. Verify one real low-cost path with permission before claiming live service support. Roll back by disabling new provider calls, restoring the previous web and API commits and retaining backward-compatible data until verification. Never replay ambiguous submissions. A passing demo build alone does not authorize a live release.
