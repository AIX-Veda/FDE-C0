import asyncio

from fastapi import APIRouter, BackgroundTasks, Depends
from fastapi.responses import StreamingResponse

from app.models.chat import ChatRequest, ChatResponse
from app.services.faq_service import answer_for, get_faqs, log_conversation

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, tasks: BackgroundTasks, faqs: list[dict] = Depends(get_faqs)) -> ChatResponse:
    reply, sources = answer_for(req.message, faqs)
    tasks.add_task(log_conversation, req.message, reply)      # runs AFTER responding
    return ChatResponse(reply=reply, sources=sources)


async def fake_tokens(text: str):
    for word in text.split():
        yield f"data: {word}\n\n"                              # SSE format
        await asyncio.sleep(0.15)
    yield "data: [DONE]\n\n"


@router.get("/chat/stream")
async def chat_stream(q: str, faqs: list[dict] = Depends(get_faqs)):
    reply, _ = answer_for(q, faqs)                             # next week: real LLM tokens
    return StreamingResponse(fake_tokens(reply), media_type="text/event-stream")
