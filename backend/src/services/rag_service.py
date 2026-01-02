import openai
from typing import List, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http import models
from .config import settings
import logging

# Configure OpenAI
openai.api_key = settings.OPENAI_API_KEY

# Configure Qdrant
qdrant_client = QdrantClient(
    url=settings.QDRANT_URL,
    api_key=settings.QDRANT_API_KEY,
    prefer_grpc=True
)

# Initialize collection if it doesn't exist
try:
    qdrant_client.get_collection("course_content")
except:
    # Create collection if it doesn't exist
    qdrant_client.create_collection(
        collection_name="course_content",
        vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE),  # OpenAI embedding size
    )

class RAGService:
    def __init__(self):
        self.client = qdrant_client
        self.collection_name = "course_content"
    
    async def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for a text using OpenAI
        """
        response = openai.Embedding.create(
            input=text,
            model="text-embedding-ada-002"
        )
        return response['data'][0]['embedding']
    
    async def store_content(self, content_id: str, content_text: str, metadata: Dict[str, Any] = None):
        """
        Store content in the vector database
        """
        embedding = await self.embed_text(content_text)
        
        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                models.PointStruct(
                    id=content_id,
                    vector=embedding,
                    payload={
                        "content": content_text,
                        "metadata": metadata or {}
                    }
                )
            ]
        )
    
    async def retrieve_content(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieve relevant content based on the query
        """
        query_embedding = await self.embed_text(query)
        
        search_results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=limit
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
    
    async def generate_response(self, query: str, context: List[Dict[str, Any]] = None) -> str:
        """
        Generate a response using OpenAI based on the query and context
        """
        if context:
            # Build context string from retrieved content
            context_str = "\n\n".join([item["content"] for item in context])
            prompt = f"Based on the following course content, answer the question: {query}\n\nCourse Content:\n{context_str}\n\nAnswer:"
        else:
            prompt = f"Answer the following question about robotics and AI: {query}"
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an AI tutor for a Physical AI & Humanoid Robotics course. Provide helpful, accurate answers based on the course content. If the information is not in the provided context, acknowledge that you don't have that specific information from the course."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message['content'].strip()

# Initialize the service
rag_service = RAGService()