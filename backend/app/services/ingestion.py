from datetime import UTC, datetime
from io import BytesIO
from pathlib import Path
from uuid import uuid4

import pandas as pd
from docx import Document as DocxDocument
from fastapi import UploadFile
from pypdf import PdfReader
from qdrant_client.http.models import PointStruct
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Document, DocumentChunk
from app.services.embeddings import embed_texts
from app.services.text import chunk_text, has_prompt_injection, sha256_text
from app.services.vector_store import VectorStore


ALLOWED_SUFFIXES = {".pdf", ".docx", ".txt", ".md", ".csv", ".xlsx", ".json", ".html"}


async def ingest_upload(file: UploadFile, workspace_id: str, session: AsyncSession) -> Document:
    content = await file.read()
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise ValueError(f"Unsupported file type: {suffix}")
    text_sections = extract_text(content, suffix)
    digest = sha256_text(content)
    document = Document(
        workspace_id=workspace_id,
        file_name=file.filename or "upload",
        mime_type=file.content_type or "application/octet-stream",
        content_hash=digest,
        processed_at=datetime.now(UTC),
        meta={"section_count": len(text_sections)},
    )
    session.add(document)
    await session.flush()
    chunks: list[DocumentChunk] = []
    vector_payloads: list[dict] = []
    for section in text_sections:
        for text, start, end in chunk_text(section["text"]):
            chunk = DocumentChunk(
                workspace_id=workspace_id,
                document_id=document.id,
                text=text,
                file_name=document.file_name,
                page=section.get("page"),
                content_hash=sha256_text(text),
                trust_score=0.8 if not has_prompt_injection(text) else 0.35,
                meta={**section, "char_start": start, "char_end": end},
            )
            chunks.append(chunk)
            vector_payloads.append(
                {
                    "workspace_id": workspace_id,
                    "source_type": "document",
                    "document_id": document.id,
                    "file_name": document.file_name,
                    "page": section.get("page"),
                    "content_hash": chunk.content_hash,
                    "trust_score": chunk.trust_score,
                    "text": text,
                    "created_at": datetime.now(UTC).isoformat(),
                }
            )
    session.add_all(chunks)
    await session.commit()
    vectors = embed_texts([chunk.text for chunk in chunks])
    points = [PointStruct(id=str(uuid4()), vector=vectors[i], payload=vector_payloads[i]) for i in range(len(chunks))]
    if points:
        VectorStore().upsert("workspace_documents", points, len(vectors[0]))
    return document


def extract_text(content: bytes, suffix: str) -> list[dict]:
    if suffix == ".pdf":
        reader = PdfReader(BytesIO(content))
        return [{"text": page.extract_text() or "", "page": i + 1} for i, page in enumerate(reader.pages)]
    if suffix == ".docx":
        doc = DocxDocument(BytesIO(content))
        return [{"text": "\n".join(p.text for p in doc.paragraphs), "section": "document"}]
    if suffix in {".csv", ".xlsx"}:
        if suffix == ".csv":
            frames = {"sheet1": pd.read_csv(BytesIO(content))}
        else:
            frames = pd.read_excel(BytesIO(content), sheet_name=None)
        return [
            {
                "text": frame.to_csv(index=False),
                "sheet_name": name,
                "columns": list(frame.columns),
                "row_range": [0, len(frame)],
            }
            for name, frame in frames.items()
        ]
    return [{"text": content.decode("utf-8", errors="ignore"), "section": "document"}]

