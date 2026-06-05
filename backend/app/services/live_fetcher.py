from datetime import UTC, datetime, timedelta

import httpx
from bs4 import BeautifulSoup
from qdrant_client.http.models import PointStruct
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import DocumentChunk, Source, SourceFetchLog
from app.services.embeddings import embed_texts
from app.services.text import chunk_text, has_prompt_injection, sha256_text
from app.services.vector_store import VectorStore


TTL_HOURS = {"news": 1, "docs": 24 * 7, "pricing": 24, "website": 24}


def is_stale(source: Source) -> bool:
    if not source.fetched_at:
        return True
    hours = TTL_HOURS.get(source.ttl_policy, 24)
    return datetime.now(UTC) - source.fetched_at > timedelta(hours=hours)


async def fetch_and_ingest(source: Source, session: AsyncSession) -> Source:
    try:
        async with httpx.AsyncClient(timeout=30, follow_redirects=True) as client:
            response = await client.get(source.source_url)
            response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        for node in soup(["script", "style", "noscript"]):
            node.decompose()
        text = "\n".join(line.strip() for line in soup.get_text("\n").splitlines() if line.strip())
        digest = sha256_text(text)
        source.content_hash = digest
        source.fetched_at = datetime.now(UTC)
        chunks = []
        payloads = []
        for chunk_text_value, start, end in chunk_text(text):
            chunk = DocumentChunk(
                workspace_id=source.workspace_id,
                document_id=source.id,
                text=chunk_text_value,
                source_type="live_source",
                file_name=source.source_url,
                content_hash=sha256_text(chunk_text_value),
                trust_score=source.trust_score if not has_prompt_injection(chunk_text_value) else 0.25,
                meta={"source_url": source.source_url, "char_start": start, "char_end": end, "fetched_at": source.fetched_at.isoformat()},
            )
            chunks.append(chunk)
            payloads.append(
                {
                    "workspace_id": source.workspace_id,
                    "source_type": "live_source",
                    "source_id": source.id,
                    "source_url": source.source_url,
                    "fetched_at": source.fetched_at.isoformat(),
                    "content_hash": chunk.content_hash,
                    "trust_score": chunk.trust_score,
                    "text": chunk_text_value,
                }
            )
        session.add_all(chunks)
        session.add(SourceFetchLog(source_id=source.id, status="success", content_hash=digest))
        vectors = embed_texts([chunk.text for chunk in chunks])
        if vectors:
            VectorStore().upsert(
                "live_sources",
                [PointStruct(id=chunk.id, vector=vectors[i], payload=payloads[i]) for i, chunk in enumerate(chunks)],
                len(vectors[0]),
            )
        await session.commit()
        return source
    except Exception as exc:
        session.add(SourceFetchLog(source_id=source.id, status="failed", error=str(exc)))
        await session.commit()
        raise

