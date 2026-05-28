# AGENTS.md

Instructions for Codex agents working in this repository.

## Project Stack

- Backend: FastAPI, SQLAlchemy, Alembic, JWT auth.
- Frontend: Vue 3 with Vite.
- Database: PostgreSQL 17 through Docker Compose.
- Docker Compose starts PostgreSQL, backend, and frontend together.

## Run The Project

From the repository root:

```powershell
docker compose up --build
```

After startup:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`

To run in the background:

```powershell
docker compose up -d --build
```

To stop containers:

```powershell
docker compose down
```

## Run Backend Locally

Install dependencies once:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

Run the API from the repository root:

```powershell
$env:DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/marketplace"
$env:JWT_SECRET_KEY="dev-secret-key"
alembic upgrade head
python -m backend.seed
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

## Run Frontend Locally

Install dependencies once:

```powershell
npm install
```

Start Vite:

```powershell
npm run dev
```

The frontend uses `VITE_API_URL`; when it is not set, it defaults to `http://localhost:8000`.

## Run Tests

Run backend tests from the repository root:

```powershell
pytest
```

Before finishing any task, run:

```powershell
pytest
```

After code changes, also verify the full containerized stack:

```powershell
docker compose up --build
```

If `docker compose up --build` is left running for verification, stop it after checking the logs or health endpoints unless the user asked to keep it running.

## Simple Testing Agent Workflow

For future agents:

1. Inspect the task and identify whether it touches backend, frontend, Docker, migrations, or tests.
2. Make the smallest focused change that satisfies the request.
3. Run targeted checks while developing when useful.
4. Always run `pytest` before handing the task back.
5. After changes, run `docker compose up --build` to confirm PostgreSQL, FastAPI, and Vue/Vite still start together.
6. Check the relevant app surface:
   - Backend health/API docs: `http://localhost:8000/health` and `http://localhost:8000/docs`
   - Frontend: `http://localhost:5173`
7. Report what changed and which checks passed. If a required check could not be run, state why clearly.

## Agent Notes

- Keep changes scoped to the requested behavior.
- Do not revert user changes unless explicitly asked.
- Prefer existing project patterns over new abstractions.
- For database changes, include Alembic migration handling where appropriate.
