import asyncio

from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI(title="Support Bot")


async def fake_tokens(text: str):
    for word in text.split():
        yield f"data: {word}\n\n"                # SSE format
        await asyncio.sleep(0.15)
    yield "data: [DONE]\n\n"


@app.get("/chat/stream")
async def chat_stream(q: str):
    answer = "Open Orders and click Track to see live status."
    return StreamingResponse(fake_tokens(answer), media_type="text/event-stream")

# Try:  curl -N "http://localhost:8000/chat/stream?q=order"     (-N = watch it arrive)
