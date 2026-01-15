from fastapi import APIRouter, HTTPException
from typing import List
from uuid import UUID
from pydantic import ValidationError
import logging

from ..models.base_entities import UserQuery, ChatResponse
from ..models.user_query import UserQueryCreate
from ..services.rag_service import RAGChatService
from ..services.textbook_service import TextbookContentService
from ..src.rag import RAGService
from ..src.vector_db import VectorDB
from ..src.logging_config import get_logger, log_safety_event

router = APIRouter()
logger = get_logger(__name__)

# These would be injected in a real application
# For now, we'll create simple instances
# VectorDB will use environment variables by default
vector_db = VectorDB()
rag_service = RAGService()
textbook_service = TextbookContentService(vector_db)
rag_chat_service = RAGChatService(rag_service, vector_db)

@router.post("/query", response_model=ChatResponse)
async def chat_query(user_query: UserQueryCreate):
    """
    Submit a user query to the RAG system and receive a response based on textbook content
    """
    try:
        logger.info(f"Processing chat query: {user_query.query_text[:50]}...")
        
        # Validate the query
        if not user_query.query_text or len(user_query.query_text.strip()) == 0:
            logger.warning("Empty query received")
            raise HTTPException(status_code=400, detail="Query text cannot be empty")
        
        if len(user_query.query_text) > 1000:
            logger.warning(f"Query too long: {len(user_query.query_text)} characters")
            raise HTTPException(status_code=400, detail="Query text exceeds 1000 character limit")
        
        # Create a UserQuery object
        from datetime import datetime
        query_obj = UserQuery(
            id=None,  # Will be generated
            query_text=user_query.query_text,
            user_id=user_query.user_id,
            timestamp=datetime.now(),
            source_context=[],
            session_id=user_query.session_id
        )
        
        # Process the query using RAG service
        response = await rag_chat_service.process_query(query_obj)
        
        logger.info(f"Successfully processed query, response ID: {response.id}")
        log_safety_event("chat_query_processed", {
            "query_length": len(user_query.query_text),
            "response_id": str(response.id),
            "user_id": str(user_query.user_id) if user_query.user_id else None
        })
        
        return response
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except ValidationError as ve:
        logger.error(f"Validation error in chat query: {ve}")
        log_safety_event("chat_query_validation_error", {
            "error": str(ve),
            "query_text": user_query.query_text[:100] + "..." if user_query.query_text else ""
        }, "ERROR")
        raise HTTPException(status_code=422, detail="Validation error")
    except Exception as e:
        logger.error(f"Unexpected error in chat query: {e}")
        log_safety_event("chat_query_error", {
            "error": str(e),
            "query_text": user_query.query_text[:100] + "..." if user_query.query_text else ""
        }, "ERROR")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/query-selected-text", response_model=ChatResponse)
async def chat_query_selected_text(
    selected_text: str,
    query: str,
    user_id: UUID = None
):
    """
    Submit a user query about selected text to the RAG system
    """
    try:
        logger.info(f"Processing selected text query: {query[:50]}...")
        
        # Validate inputs
        if not selected_text or len(selected_text.strip()) == 0:
            logger.warning("Empty selected text received")
            raise HTTPException(status_code=400, detail="Selected text cannot be empty")
        
        if not query or len(query.strip()) == 0:
            logger.warning("Empty query received for selected text")
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        if len(selected_text) > 5000:
            logger.warning(f"Selected text too long: {len(selected_text)} characters")
            raise HTTPException(status_code=400, detail="Selected text exceeds 5000 character limit")
        
        if len(query) > 1000:
            logger.warning(f"Query too long: {len(query)} characters")
            raise HTTPException(status_code=400, detail="Query exceeds 1000 character limit")
        
        # Process the query about selected text
        response = await rag_chat_service.process_selected_text_query(selected_text, query, user_id)
        
        logger.info(f"Successfully processed selected text query, response ID: {response.id}")
        log_safety_event("chat_selected_text_query_processed", {
            "query_length": len(query),
            "selected_text_length": len(selected_text),
            "response_id": str(response.id),
            "user_id": str(user_id) if user_id else None
        })
        
        return response
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except ValidationError as ve:
        logger.error(f"Validation error in selected text query: {ve}")
        log_safety_event("chat_selected_text_query_validation_error", {
            "error": str(ve),
            "query": query[:100] + "..." if query else "",
            "selected_text": selected_text[:100] + "..." if selected_text else ""
        }, "ERROR")
        raise HTTPException(status_code=422, detail="Validation error")
    except Exception as e:
        logger.error(f"Unexpected error in selected text query: {e}")
        log_safety_event("chat_selected_text_query_error", {
            "error": str(e),
            "query": query[:100] + "..." if query else "",
            "selected_text": selected_text[:100] + "..." if selected_text else ""
        }, "ERROR")
        raise HTTPException(status_code=500, detail="Internal server error")