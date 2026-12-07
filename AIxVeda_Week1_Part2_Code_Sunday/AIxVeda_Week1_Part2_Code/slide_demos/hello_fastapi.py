from fastapi import FastAPI

app = FastAPI(title="Support Bot")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
