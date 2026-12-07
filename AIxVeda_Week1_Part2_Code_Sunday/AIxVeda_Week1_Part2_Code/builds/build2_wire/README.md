# Build 2 · Wire it up properly (8 min)

Split `api.py` into `routers/`, `services/` and `models/`. Add `Settings` with `Depends(get_settings)`, CORS, the request-ID and timing middleware, and `GET /chat/stream`.

Finished version: `support_bot/`

```
cd support_bot
cp .env.example .env
python -m venv .venv && source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Each request prints a line like `[a1b2c3d4] POST /chat 200 4ms`.

Run the smoke tests:  `pytest -q`

Part 1's demo script is now `python -m app.cli_demo`.
