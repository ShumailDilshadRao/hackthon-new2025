from typing import List, Dict, Any
from .rag_service import rag_service
import logging

class ContentService:
    def __init__(self):
        self.rag_service = rag_service
    
    async def index_course_content(self, content_id: str, content_text: str, metadata: Dict[str, Any] = None):
        """
        Index course content in the vector database
        """
        try:
            await self.rag_service.store_content(content_id, content_text, metadata)
            logging.info(f"Successfully indexed content with ID: {content_id}")
        except Exception as e:
            logging.error(f"Error indexing content {content_id}: {str(e)}")
            raise e
    
    async def search_content(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search for content based on a query
        """
        try:
            results = await self.rag_service.retrieve_content(query, limit)
            return results
        except Exception as e:
            logging.error(f"Error searching content: {str(e)}")
            return []

# Initialize the service
content_service = ContentService()