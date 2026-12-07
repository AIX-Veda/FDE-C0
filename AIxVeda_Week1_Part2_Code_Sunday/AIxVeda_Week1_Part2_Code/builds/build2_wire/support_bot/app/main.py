"""Build 2: the finished Support Bot API.
Run from the support_bot folder:  uvicorn app.main:app --reload
(Part 1's demo script is now app/cli_demo.py)
"""
import time
import uuid

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routers import chat, faqs, health

settings = get_settings()
app = FastAPI(title="Support Bot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_id_and_timing(request, call_next):
    request_id = uuid.uuid4().hex[:8]
    start = time.perf_counter()
    response = await call_next(request)
    ms = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request_id
    print(f"[{request_id}] {request.method} {request.url.path} {response.status_code} {ms:.0f}ms")
    return response


app.include_router(health.router)
app.include_router(faqs.router)
app.include_router(chat.router)
