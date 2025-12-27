from qdrant_client import QdrantClient as Qdrant
from qdrant_client.http.models import PointStruct, VectorParams, Distance
from typing import List, Dict, Any, Optional
import uuid
import os
from dotenv import load_dotenv

load_dotenv()

class QdrantClient:
    def __init__(self):
        # Initialize Qdrant client - using local for development, cloud for production
        self.client = Qdrant(
            url=os.getenv("QDRANT_URL"),  # For Qdrant Cloud
            api_key=os.getenv("QDRANT_API_KEY"),
            # Or for local: host="localhost", port=6333
        )
        self.collection_name = os.getenv("QDRANT_COLLECTION_NAME", "ai_native_book")
        self.vector_size = int(os.getenv("VECTOR_SIZE", "384"))  # Default for sentence-transformers
        self.distance = Distance.COSINE

        # Create collection if it doesn't exist
        self._create_collection()

    def _create_collection(self):
        """Create the collection if it doesn't exist"""
        try:
            collections = self.client.get_collections()
            collection_names = [c.name for c in collections.collections]

            if self.collection_name not in collection_names:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=self.vector_size,
                        distance=self.distance
                    )
                )
                print(f"Created collection: {self.collection_name}")
        except Exception as e:
            print(f"Error creating collection: {e}")

    async def embed_text(self, text: str) -> List[float]:
        """
        Create embedding for a text using a pre-trained model
        In a real implementation, this would use sentence-transformers or OpenAI embeddings
        """
        # Mock embedding function - in real implementation would use actual embedding model
        import random
        return [random.random() for _ in range(self.vector_size)]

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """
        Create embeddings for multiple texts
        """
        embeddings = []
        for text in texts:
            embedding = await self.embed_text(text)
            embeddings.append(embedding)
        return embeddings

    async def add_texts(
        self,
        texts: List[str],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None
    ) -> List[str]:
        """
        Add texts to the vector store
        """
        if ids is None:
            ids = [str(uuid.uuid4()) for _ in texts]

        if metadatas is None:
            metadatas = [{} for _ in texts]

        # Create embeddings
        embeddings = await self.embed_texts(texts)

        # Prepare points for insertion
        points = [
            PointStruct(
                id=ids[i],
                vector=embeddings[i],
                payload={
                    "content": texts[i],
                    "metadata": metadatas[i]
                }
            )
            for i in range(len(texts))
        ]

        # Insert points into collection
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

        return ids

    async def similarity_search(
        self,
        query: str,
        k: int = 4,
        filter_dict: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Perform similarity search
        """
        query_embedding = await self.embed_text(query)

        search_results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=k,
            with_payload=True
        )

        results = []
        for result in search_results:
            results.append({
                "id": result.id,
                "content": result.payload["content"],
                "metadata": result.payload["metadata"],
                "score": result.score
            })

        return results

    async def delete_texts(self, ids: List[str]) -> bool:
        """
        Delete texts by their IDs
        """
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=ids
            )
            return True
        except Exception:
            return False