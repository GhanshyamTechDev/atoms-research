# Atoms Research project status

## Phase 1 · 2026-12-17

The sample works end to end on Windows. Hosted verification is pending. The scaffold is based on the initial README commit (`c23d6ca`) in `GhanshyamTechDev/atoms-research` on `main`. Before the first code push, the frontend production build and all six current backend tests passed, including the two topic-search cases.

| Area | Verification | Result |
| --- | --- | --- |
| Scaffold | Read PRD, engineering runbook and README. Inspected the React form, FastAPI routes, fixed notes, dependency manifests and CI workflow. | The browser submits a keyword query to a separate API. The sample uses no database or AI provider. |
| Frontend | Node 24.21.0, npm 11.19.0, `npm ci`, `npm ls --depth=0`, `npm run build` | Dependencies resolved. TypeScript and Vite produced `frontend/dist`. Motion emitted the documented module directive warnings. |
| Backend | Python 3.12.10 in `backend/.venv`, installed pinned requirements, ran `pip check` and `python -m unittest -v` from `backend` | Dependencies consistent. All four tests passed, covering health, the example query, invalid input and allowed/rejected CORS origins. |
| Local services | Vite at http://localhost:5173 and FastAPI at http://localhost:8000 | The frontend and API docs returned HTTP 200. Health reported `atoms-research`, `demo`, `ok`. |
| Browser communication | Headless Chrome on Windows at 360, 390, 768 and 1440 px. Reloaded a local deep link and submitted the prefilled question with Enter. | At every width, the API returned HTTP 200 with the expected CORS origin. React displayed Guide 1. No page-level horizontal overflow. Browser requests used only the two local origins. |
| Empty evidence and failure | Entered an unmatched query, interrupted the next API call, then restored connectivity and retried with Storage. | The page showed the no-passage message, displayed an alert on failure and returned Guide 2 on recovery. |
| Deployment configuration | Parsed the root Render Blueprint and frontend Vercel configuration. Checked the service root, free plan, health path and existence of the configured frontend build output. | Render runs one Uvicorn worker. Vercel uses Node 24, Vite and the SPA rewrite. The README covers origin configuration. |
| Credential handling | Checked Git ignore behavior for local environments and dependency directories. Reviewed the environment template fields. | Only example environment files appear in the Git candidate file list. No credentials were needed for setup. |

## Hosted release gate

GitHub Actions reported success for the `dev` baseline at `d581136`. The Vercel repository import requires a GitHub login connection for the target account. Render account access is pending. Hosted URLs, cold-start behavior and paired rollback still require verification.

| Evidence | Status |
| --- | --- |
| Release commit, rollback commit, Vercel URL, Render health URL | Pending first hosted deployment |
| Hosted sample displays AI story ideas, cross-origin browser request succeeds, deep link survives refresh, service wakes after idle | Pending smoke test on assigned origins. Record date, browser/device and observed results here. |
| Recovery rehearsal and CI run | Hosted recovery rehearsal and GitHub Actions results pending |

## YouTube discovery revision

The v3 starter uses synthetic story fixtures and retains Guide 1 as a regression case. The first live proof now checks a regional YouTube chart and independent news sources separately. PDF search is deferred. Authentication, R2 uploads, MongoDB, Qdrant, LangChain and Gemini remain future milestones. The live UI will add shadcn/ui primitives as dialogs and sheets land.

### First sprint · keyless discovery verification

`/demo/evidence` submits to `POST /api/v1/demo/discovery`. Both provider adapters use fictional observations frozen at 2026-12-17 12:00 UTC. The AI case scores 80/100 and exposes its four components and two dated excerpts. The chart stays visible when news has no eligible stories. Production feeds, regional chart access and private workflows remain pending.

All 13 backend tests and the production build passed locally. Contract tests exercise stale and syndicated items, future dates, prior coverage, chart independence, partial results and sanitized total outage. Headless Chrome verified the real local HTTP flow, keyboard evidence disclosure, deep-link refresh and absence of horizontal overflow at 360, 390, 768 and 1440 px. The default local frontend and API use ports 5173 and 8000.
