# Atoms Research

Open [PRD.md](PRD.md) for the implementation plan and [ENGINEERING.md](ENGINEERING.md) for deployment and shared requirements. See [desktop](previews/desktop.png) and [mobile](previews/mobile.png).

## Run the starter

Use Node 24 with npm and Python 3.12. Extract outside any other application. Start one sample at a time with these default ports. Both commands begin at this repository root.

### PowerShell terminal 1

```powershell
Set-Location backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

On macOS or Linux create the environment with python3.12 -m venv .venv and use .venv/bin/python for the remaining Python commands.

### Terminal 2

```sh
cd frontend
npm ci
npm run build
npm run dev -- --port 5173 --strictPort
```

Open http://localhost:5173 and submit the prefilled example. Expect two fictional AI story ideas. Check http://localhost:8000/health and http://localhost:8000/docs. No .env file is needed. The backend reads FRONTEND_URL from its process environment. Vite reads VITE_API_BASE_URL at build time. For concurrent apps assign different port pairs and set both origins accordingly.

## Before live use

See [PROJECT_STATUS.md](PROJECT_STATUS.md) for local test results and hosted verification. For the first deployment, import the root `render.yaml` as a Render Blueprint and select `frontend` as the Vercel project root. Set `VITE_API_BASE_URL` in Vercel to the assigned Render HTTPS origin and rebuild. Set `FRONTEND_URL` on Render to the exact Vercel HTTPS origin and redeploy. Both values are public origins without paths or trailing slashes. The sample requires no provider credentials.

The sample POST /api/v1/demo accepts a query from 1 to 300 characters and returns lines of deterministic sample text. It does not authenticate, call providers or store requests. Keep private data out of sample inputs. Adding API keys alone cannot enable live features. Implement the numbered milestones in the PRD. Run the included GitHub Actions workflow on each change. Vite may report non-blocking module directive warnings from Motion.

| Release evidence | Value to record |
|---|---|
| Commit and previous stable commit | Pending |
| Vercel URL and Render /health URL | Pending |
| Deployed sample, refresh and cold start | Pending |
| Live proof, isolation and quota tests | Pending |
| Rollback and recovery rehearsal | Pending |
