from typing import List, Dict, Any
from .rag_service import rag_service
import logging

class ChatService:
    def __init__(self):
        self.rag_service = rag_service
    
    async def process_user_message(self, user_message: str, session_context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Process a user message and generate an appropriate response
        """
        try:
            # Retrieve relevant content from the RAG system
            relevant_content = await self.rag_service.retrieve_content(user_message)
            
            # Generate a response using the RAG system
            response = await self.rag_service.generate_response(user_message, relevant_content)
            
            # Prepare the response with sources
            result = {
                "response": response,
                "sources": [
                    {
                        "id": item["id"],
                        "title": item["metadata"].get("title", "Unknown"),
                        "content_snippet": item["content"][:200] + "..." if len(item["content"]) > 200 else item["content"]
                    }
                    for item in relevant_content
                ]
            }
            
            return result
        except Exception as e:
            logging.error(f"Error processing user message: {str(e)}")
            return {
                "response": "I'm sorry, I encountered an error processing your request. Please try again.",
                "sources": []
            }

# Initialize the service
chat_service = ChatService()