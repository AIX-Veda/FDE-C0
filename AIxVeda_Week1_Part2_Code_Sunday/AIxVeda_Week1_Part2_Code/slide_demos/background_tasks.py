from fastapi import BackgroundTasks, FastAPI
from pydantic import BaseModel

app = FastAPI(title="Support Bot")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


def log_conversation(message: str, reply: str) -> None:
    print(f"[background] logging: {message!r} -> {reply!r}")   # a file today, the database in Part 3


def answer(message: str) -> str:
    return "Open Orders and click Track."


@app.post("/chat")
def chat(req: ChatRequest, tasks: BackgroundTasks) -> ChatResponse:
    reply = answer(req.message)
    tasks.add_task(log_conversation, req.message, reply)   # runs AFTER responding
    return ChatResponse(reply=reply)
