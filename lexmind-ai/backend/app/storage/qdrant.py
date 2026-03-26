import os
from qdrant_client import AsyncQdrantClient
from qdrant_client.models import Distance, VectorParams

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
qdrant_client = AsyncQdrantClient(url=QDRANT_URL)

async def init_qdrant():
    collections = await qdrant_client.get_collections()
    if not any(c.name == "cases" for c in collections.collections):
        await qdrant_client.create_collection(
            collection_name="cases",
            vectors_config=VectorParams(size=768, distance=Distance.COSINE)
        )
        print("Qdrant collection 'cases' created.")
