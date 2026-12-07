# AIxVeda · Week 1 · Part 2 · Code pack
Developer tools, web APIs and FastAPI

**Start with `LECTURE_COMMANDS.md`.** It has every command from the lecture in a copy-paste box, with one line explaining each.

## What is in here

| Folder or file | What it is |
|---|---|
| `LECTURE_COMMANDS.md` | Copy-paste commands for the whole lecture |
| `starter/support_bot/` | Part 1's finished project. The starting point for the live demos |
| `builds/build1_api/` | Build 1 solution: the Support Bot as an API (`app/api.py`) |
| `builds/build2_wire/` | Build 2 solution: routers, services, models, settings, middleware, streaming, tests |
| `slide_demos/` | One small runnable file per code slide (hello, routes, models, DI, middleware, SSE, background tasks) |
| `httpx_demos/` | `httpx_basics.py`, `retry_backoff.py`, and `local_flaky_server.py` (a fake httpbin for when the venue network blocks it) |
| `demo_files/` | `app.log` for the grep demo, `git_conflict_demo.sh` for the merge-conflict demo |
| `postman/` | Postman collection (5 requests with test scripts) and a `local` environment |
| `prompts/` | The smoke-test prompt for the coding agent, with the review checklist |
| `requirements.txt` | Everything needed for the demos |

## Quick setup (Mac, or Ubuntu in WSL on Windows)

```
cd AIxVeda_Week1_Part2_Code
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows: use the **Ubuntu (WSL)** terminal and keep the folder inside `~/projects`, not on `C:\`.

## Tested

The Build 2 smoke tests pass (10 of 10), Build 1 and Build 2 run and answer on every endpoint, all `slide_demos` import and start, the httpx and retry demos run against the local server, and the git conflict demo produces a real conflict.
