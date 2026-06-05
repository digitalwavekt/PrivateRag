from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user
from app.core.db import get_session
from app.models import Source, User
from app.services.live_fetcher import fetch_and_ingest, is_stale

router = APIRouter()


@router.get("/sources")
async def list_sources(user: User = Depends(current_user), session: AsyncSession = Depends(get_session)) -> list[dict]:
    rows = await session.scalars(select(Source).where(Source.workspace_id == user.workspace_id))
    return [
        {"id": s.id, "url": s.source_url, "fetched_at": s.fetched_at, "ttl_policy": s.ttl_policy, "stale": is_stale(s)}
        for s in rows
    ]


@router.post("/sources/refresh")
@router.post("/api/sources/refresh")
async def refresh_source(source_id: str, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)) -> dict:
    source = await session.get(Source, source_id)
    if not source or source.workspace_id != user.workspace_id:
        raise HTTPException(404, "Source not found")
    await fetch_and_ingest(source, session)
    return {"source_id": source.id, "fetched_at": source.fetched_at, "freshness_status": "fresh"}

