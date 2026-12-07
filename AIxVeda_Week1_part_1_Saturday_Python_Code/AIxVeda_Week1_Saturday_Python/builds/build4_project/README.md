# Build 4 · Turn it into a real project (slide 46)

**Steps**
1. Move your code into `app/faqs.py` and `app/models.py`, and import them in `app/main.py`
2. `uv init` → `uv add pydantic python-dotenv`
3. Read `FAQ_PATH` from `.env`
4. Run 3 fake API calls one after another, then with `asyncio.gather`, and print both timings

**Expected output**
```
sequential: 6.0s
async:      2.0s
```

The finished version is in `solution/support_bot/`. This is the folder we start from on Sunday.

**Run the solution**
```bash
cd solution/support_bot
cp .env.example .env
uv run python -m app.main        # or: python -m app.main  (inside an activated venv)
```
