from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, PointStruct, VectorParams

from app.core.config import settings


class VectorStore:
    def __init__(self) -> None:
        self.client = QdrantClient(url=str(settings.qdrant_url))

    def ensure_collection(self, name: str, size: int) -> None:
        collections = {c.name for c in self.client.get_collections().collections}
        if name not in collections:
            self.client.create_collection(name, vectors_config=VectorParams(size=size, distance=Distance.COSINE))

    def upsert(self, collection: str, points: list[PointStruct], vector_size: int) -> None:
        self.ensure_collection(collection, vector_size)
        self.client.upsert(collection_name=collection, points=points)

    def search(self, collection: str, vector: list[float], limit: int, filters: dict | None = None):
        query_filter = None
        return self.client.search(collection_name=collection, query_vector=vector, limit=limit, query_filter=query_filter)

