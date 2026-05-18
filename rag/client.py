from qdrant_client import AsyncQdrantClient
from apps.api.config import get_settings

settings = get_settings()

class RAGClient:
    def __init__(self):
        self.client = AsyncQdrantClient(url=settings.qdrant_url, api_key=settings.qdrant_api_key or None)

    async def search(self, query: str, filter_metadata: dict = None, limit: int = 5):
        # Placeholder: in production, embed query and search Qdrant
        return []
