# Build 1 · The Support Bot API (8 min)

Start from Part 1's `support_bot`. Add `app/api.py` with:
`GET /health`, `GET /faqs/search?q=`, `POST /chat`.

Finished version: `support_bot/app/api.py`

```
cd support_bot
cp .env.example .env
python -m venv .venv && source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.api:app --reload
```

Test: http://localhost:8000/docs, or

```
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message": "refund"}'
```
