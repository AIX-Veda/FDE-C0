import time
import uuid

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Support Bot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],   # your UI (Streamlit, Part 3)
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


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

# Try:  curl -i http://localhost:8000/health     (look for the X-Request-ID header)
