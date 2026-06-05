from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user
from app.core.config import settings
from app.core.db import get_session
from app.models import Message, User
from app.schemas import ChatRequest, ChatResponse
from app.services.llm import chat_completion
from app.services.retrieval import retrieve_context

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
@router.post("/rag/query", response_model=ChatResponse)
@router.post("/api/rag/query", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    user: User = Depends(current_user),
    session: AsyncSession = Depends(get_session),
) -> ChatResponse:
    question = next((m.content for m in reversed(payload.messages) if m.role == "user"), "")
    contexts = retrieve_context(question, user.workspace_id, "workspace_documents", 8)
    if payload.use_live_data:
        contexts += retrieve_context(question, user.workspace_id, "live_sources", 4)
    answer = await chat_completion([m.model_dump() for m in payload.messages], contexts, payload.model)
    citations = [
        {
            "source": c.get("file_name") or c.get("source_url"),
            "page": c.get("page"),
            "fetched_at": c.get("fetched_at"),
            "score": c.get("score"),
        }
        for c in contexts[:12]
    ]
    return ChatResponse(answer=answer, citations=citations, confidence=0.74 if citations else 0.45)


@router.post("/v1/chat/completions")
async def openai_compatible(payload: ChatRequest, user: User = Depends(current_user)) -> dict:
    question = next((m.content for m in reversed(payload.messages) if m.role == "user"), "")
    contexts = retrieve_context(question, user.workspace_id, "workspace_documents", 8)
    answer = await chat_completion([m.model_dump() for m in payload.messages], contexts, payload.model)
    return {
        "id": "dw-chat",
        "object": "chat.completion",
        "model": payload.model or settings.llm_model,
        "choices": [{"index": 0, "message": {"role": "assistant", "content": answer}, "finish_reason": "stop"}],
    }

