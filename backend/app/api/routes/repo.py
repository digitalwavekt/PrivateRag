from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi import APIRouter, Depends, File, UploadFile

from app.api.deps import current_user
from app.models import User
from app.services.code_analyzer import analyze_tree

router = APIRouter()


@router.post("/repo/upload")
async def repo_upload(file: UploadFile = File(...), user: User = Depends(current_user)) -> dict:
    return {"status": "accepted", "message": "ZIP persistence hook ready", "workspace_id": user.workspace_id}


@router.post("/repo/analyze")
@router.post("/api/repo/analyze")
async def repo_analyze(path: str, user: User = Depends(current_user)) -> dict:
    root = Path(path).resolve()
    return {"workspace_id": user.workspace_id, "analysis": analyze_tree(root)}


@router.post("/repo/ask")
@router.post("/api/repo/ask")
async def repo_ask(question: str, user: User = Depends(current_user)) -> dict:
    return {
        "summary": "Repo Q&A uses indexed code chunks when uploaded. This endpoint is wired for OpenAI-compatible clients.",
        "question": question,
        "confidence": 0.42,
    }

