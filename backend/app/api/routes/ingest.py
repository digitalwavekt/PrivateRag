from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user
from app.core.db import get_session
from app.models import User
from app.schemas import UrlIngestRequest
from app.services.ingestion import ingest_upload
from app.services.live_fetcher import fetch_and_ingest
from app.models import Source

router = APIRouter()


@router.post("/files/upload")
@router.post("/api/ingest/file")
async def upload_file(
    file: UploadFile = File(...),
    user: User = Depends(current_user),
    session: AsyncSession = Depends(get_session),
) -> dict:
    try:
        document = await ingest_upload(file, user.workspace_id, session)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    return {"document_id": document.id, "file_name": document.file_name, "status": document.status}


@router.post("/ingest/url")
@router.post("/api/ingest/url")
async def ingest_url(
    payload: UrlIngestRequest,
    user: User = Depends(current_user),
    session: AsyncSession = Depends(get_session),
) -> dict:
    source = Source(
        workspace_id=user.workspace_id,
        source_url=payload.url,
        ttl_policy=payload.ttl_policy,
        trust_score=payload.trust_score,
    )
    session.add(source)
    await session.flush()
    await fetch_and_ingest(source, session)
    return {"source_id": source.id, "url": source.source_url, "fetched_at": source.fetched_at}

