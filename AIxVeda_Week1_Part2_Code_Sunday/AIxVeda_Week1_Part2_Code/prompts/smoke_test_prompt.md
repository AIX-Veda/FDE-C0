# Prompt for the coding agent (Claude Code or Cursor)

Open the finished `support_bot` project, start the agent, and paste:

```
Write a smoke test for the FastAPI app in app/.
- One pytest test per endpoint in the routers (read them, don't guess).
- Check the status code AND the main fields of the JSON body.
- Use FastAPI's TestClient.
- Don't change any app code.
- Run the tests and show me the output.
```

## Review checklist (do this every time)
- Did it cover **every** endpoint?
- Does it check response bodies, not just `200`?
- Did it change any app code? (It shouldn't.)
- Run `pytest -q` yourself before you trust it.

A reference answer is in `builds/build2_wire/support_bot/tests/test_smoke.py`. Show it only after the agent has written its own.
