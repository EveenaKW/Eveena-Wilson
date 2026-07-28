import os
import uuid
from dotenv import load_dotenv

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

# Load .env
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# Connect to Qdrant Cloud
client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY,
)

COLLECTION_NAME = "perfume_users"

# Create collection if it doesn't exist
collections = client.get_collections().collections
collection_names = [c.name for c in collections]

if COLLECTION_NAME not in collection_names:
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=512,
            distance=Distance.COSINE
        )
    )


# -----------------------------
# Save Face Embedding
# -----------------------------
def save_face(embedding):

    user_id = str(uuid.uuid4())

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=user_id,
                vector=embedding.tolist(),
                payload={
                    "status": "active"
                }
            )
        ]
    )

    return user_id


# -----------------------------
# Search Face Embedding
# -----------------------------
def search_face(embedding):

    result = client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding.tolist(),
        limit=1
    )

    if len(result.points) == 0:
        return None

    best_match = result.points[0]

    print("Similarity Score:", best_match.score)

    if best_match.score >= 0.75:
        return best_match.id

    return None