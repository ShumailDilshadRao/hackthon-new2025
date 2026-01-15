from typing import List, Tuple
from uuid import UUID
import logging
from ..models.base_entities import UserQuery, ChatResponse
from ..src.rag import RAGService
from ..src.vector_db import VectorDB
from ..src.logging_config import get_logger, log_safety_event
from datetime import datetime

logger = get_logger(__name__)

class RAGChatService:
    def __init__(self, rag_service: RAGService, vector_db: VectorDB):
        self.rag_service = rag_service
        self.vector_db = vector_db
        self.queries: List[UserQuery] = []
        self.responses: List[ChatResponse] = []
        
    async def process_query(self, query: UserQuery) -> ChatResponse:
        """Process a user query and return a response using RAG"""
        try:
            logger.info(f"Processing user query: {query.query_text[:50]}...")
            
            # For now, we'll use a simple approach to retrieve relevant content
            # In a real implementation, this would use embeddings to find relevant content
            # from the vector database
            relevant_content = await self._retrieve_relevant_content(query.query_text)
            
            # Generate response using RAG
            response_text = self.rag_service.generate_response(query.query_text, relevant_content)
            
            # Create chat response
            chat_response = ChatResponse(
                id=None,  # Will be generated
                response_text=response_text,
                query_id=query.id,
                source_documents=[str(doc) for doc in relevant_content] if relevant_content else [],
                confidence_score=0.85,  # Placeholder confidence score
                timestamp=datetime.now(),
                selected_text=query.query_text  # For general queries, the query itself is the "selected" text
            )
            
            self.responses.append(chat_response)
            
            logger.info(f"Generated response for query ID: {query.id}")
            log_safety_event("query_processed", {
                "query_id": str(query.id),
                "response_length": len(response_text),
                "source_count": len(relevant_content) if relevant_content else 0
            })
            
            return chat_response
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            log_safety_event("query_processing_error", {
                "query_id": str(query.id) if query.id else "unknown",
                "error": str(e)
            }, "ERROR")
            raise

    async def process_selected_text_query(self, selected_text: str, query: str, user_id: UUID = None) -> ChatResponse:
        """Process a query about selected text and return a response using RAG"""
        try:
            logger.info(f"Processing selected text query: {query[:50]}...")
            
            # Combine the selected text with the query for better context
            full_query = f"Context: {selected_text}\n\nQuestion: {query}"
            
            # Retrieve relevant content based on the selected text
            relevant_content = await self._retrieve_relevant_content(selected_text)
            
            # Generate response using RAG
            response_text = self.rag_service.generate_response(full_query, relevant_content)
            
            # Create user query object
            user_query = UserQuery(
                id=None,  # Will be generated
                query_text=query,
                user_id=user_id,
                timestamp=datetime.now(),
                source_context=[selected_text[:100] + "..." if len(selected_text) > 100 else selected_text],
                session_id=None  # Would come from session management
            )
            self.queries.append(user_query)
            
            # Create chat response
            chat_response = ChatResponse(
                id=None,  # Will be generated
                response_text=response_text,
                query_id=user_query.id,
                source_documents=[str(doc) for doc in relevant_content] if relevant_content else [],
                confidence_score=0.90,  # Higher confidence for selected text queries
                timestamp=datetime.now(),
                selected_text=selected_text
            )
            self.responses.append(chat_response)
            
            logger.info(f"Generated selected text response for query: {query[:50]}...")
            log_safety_event("selected_text_query_processed", {
                "query": query[:50] + "...",
                "selected_text_length": len(selected_text),
                "response_length": len(response_text)
            })
            
            return chat_response
        except Exception as e:
            logger.error(f"Error processing selected text query: {e}")
            log_safety_event("selected_text_query_error", {
                "query": query[:50] + "...",
                "selected_text_length": len(selected_text) if selected_text else 0,
                "error": str(e)
            }, "ERROR")
            raise

    async def _retrieve_relevant_content(self, query_text: str) -> List[str]:
        """Retrieve relevant content from the vector database based on the query"""
        try:
            # Get embeddings for the query
            query_embeddings = self.rag_service.get_embeddings([query_text])
            
            # Search the vector database for similar content
            # For now, returning a placeholder - in real implementation:
            # results = self.vector_db.search(query_embeddings[0], limit=5)
            # return [result.payload["text"] for result in results]
            
            # Placeholder implementation - return some relevant content
            # In a real implementation, this would search the vector DB
            logger.info(f"Retrieved relevant content for query: {query_text[:50]}...")
            return [
                "Physical AI represents a paradigm shift in artificial intelligence, where intelligence emerges not from abstract algorithms alone, but from the interaction between computational processes and physical systems.",
                "Embodied Intelligence: Intelligence emerges from physical embodiment, sensorimotor loops, and real-world constraints.",
                "The sensorimotor loop is the fundamental mechanism by which embodied agents interact with their environment."
            ]
        except Exception as e:
            logger.error(f"Error retrieving relevant content: {e}")
            log_safety_event("content_retrieval_error", {
                "query_text": query_text[:50] + "...",
                "error": str(e)
            }, "ERROR")
            return []  # Return empty list if retrieval fails