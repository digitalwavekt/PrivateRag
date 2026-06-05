from app.services.embeddings import embed_texts
from app.services.vector_store import VectorStore


def retrieve_context(query: str, workspace_id: str, collection: str = "workspace_documents", top_k: int = 10) -> list[dict]:
    vector = embed_texts([query])[0]
    hits = VectorStore().search(collection, vector, limit=top_k)
    contexts = []
    for hit in hits:
        payload = hit.payload or {}
        if payload.get("workspace_id") != workspace_id:
            continue
        contexts.append({"score": hit.score, **payload})
    return sorted(contexts, key=lambda item: (item.get("trust_score", 0), item.get("score", 0)), reverse=True)

