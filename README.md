# Simple HTTP API

A tiny FastAPI service with `/health` and `/hello`, packaged with Docker Compose. Needs only Docker.

## Start

```
docker compose up --build -d
```

The service listens on http://localhost:8000.

## Check it's healthy

```
curl http://localhost:8000/health    # {"status":"healthy"}
curl http://localhost:8000/hello     # {"message":"Hello, welcome!"}
docker compose ps                    # STATUS shows (healthy) after ~10s
```

On Windows PowerShell, use `Invoke-RestMethod <url>` instead of `curl`.

## How it stays up

- `restart: unless-stopped` restarts the container if the process exits unexpectedly.
- A health check hits `/health` every 10s and marks the container `unhealthy` after 3 failures.

## Tests

```
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1   |  Mac/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```

## How I verified

- Tests: 2 passed.
- Crash recovery: I made the process exit from inside the container:
  `docker compose exec api python -c "import os,signal; os.kill(1, signal.SIGTERM)"`
  - StartedAt before: 2026-12-01T17:17:57.682432083Z
  - StartedAt after: 2026-12-01T17:19:38.192620923Z 
- `docker kill` does not trigger the restart policy because Docker treats it as a manual stop, so I didn't use it for this test.

## Runbook

- **Alert on:** `/health` failing 3 checks in a row, or the container restarting repeatedly (for example more than 3 times in 10 minutes). One restart is recovery. Repeated restarts mean a crash loop.
- **Investigate:** `docker compose ps`, then `docker compose logs --tail 50 api`.
- **Restart manually:** `docker compose restart api`.

## Built with Codex

Codex wrote the first version. I ran it, tested crash recovery myself, pinned dependencies, tightened the health check interval, and wrote this README.

## What I'd change

Compose only reports an unhealthy container. It doesn't restart one that is running but hung. I'd move this to Kubernetes (kind), where a liveness probe restarts it.

Not done: kind/Terraform and zero-downtime updates (kept to the one-hour budget).

## Stop

```
docker compose down
```