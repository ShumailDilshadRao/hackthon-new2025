from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID, uuid4
from .base_entities import ChatResponse

# ChatResponse model is already defined in base_entities.py
# This file can contain additional ChatResponse-specific functionality if needed

class ChatResponseCreate(BaseModel):
    response_text: str
    query_id: UUID
    source_documents: List[str] = []
    confidence_score: float
    selected_text: Optional[str] = None

class ChatResponseUpdate(BaseModel):
    response_text: Optional[str] = None
    source_documents: Optional[List[str]] = None
    confidence_score: Optional[float] = None
    selected_text: Optional[str] = None