from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict, Any
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class VectorDB:
    def __init__(self, host: str = None, api_key: str = None, collection_name: str = None):
        # Use environment variables if not provided
        self.host = host or os.getenv("QDRANT_HOST")
        self.api_key = api_key or os.getenv("QDRANT_API_KEY")
        self.collection_name = collection_name or os.getenv("QDRANT_COLLECTION_NAME", "textbook_content")

        # Initialize client with environment variables
        if self.host and self.api_key:
            self.client = QdrantClient(
                url=self.host,
                api_key=self.api_key,
            )
        else:
            # Fallback to local Qdrant if environment variables are not set
            self.client = QdrantClient(host="localhost", port=6333)

        logger.info(f"VectorDB initialized with host: {self.host}, collection: {self.collection_name}")
        
    def create_collection(self):
        """Create a collection for textbook content if it doesn't exist"""
        try:
            # Check if collection exists
            collections = self.client.get_collections()
            collection_names = [c.name for c in collections.collections]
            
            if self.collection_name not in collection_names:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(
                        size=1536,  # Size for OpenAI embeddings
                        distance=models.Distance.COSINE
                    )
                )
                logger.info(f"Created collection: {self.collection_name}")
            else:
                logger.info(f"Collection {self.collection_name} already exists")
        except Exception as e:
            logger.error(f"Error creating collection: {e}")
            raise

    def add_texts(self, texts: List[str], metadatas: List[Dict[str, Any]], ids: List[str]):
        """Add texts to the vector database"""
        try:
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=idx,
                        vector=[0.0] * 1536,  # Placeholder - in real implementation, these would be actual embeddings
                        payload={
                            "text": text,
                            "metadata": metadata
                        }
                    )
                    for idx, text, metadata in zip(ids, texts, metadatas)
                ]
            )
            logger.info(f"Added {len(texts)} texts to collection")
        except Exception as e:
            logger.error(f"Error adding texts: {e}")
            raise

    def search(self, query_vector: List[float], limit: int = 10):
        """Search for similar texts in the vector database"""
        try:
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit
            )
            return results
        except Exception as e:
            logger.error(f"Error searching: {e}")
            raise