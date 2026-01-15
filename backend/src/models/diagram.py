from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID
from .base_entities import Diagram

# Diagram model is already defined in base_entities.py
# This file can contain additional Diagram-specific functionality if needed

class DiagramCreate(BaseModel):
    title: str
    description: str
    file_path: str
    textbook_content_id: UUID

class DiagramUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    file_path: Optional[str] = None