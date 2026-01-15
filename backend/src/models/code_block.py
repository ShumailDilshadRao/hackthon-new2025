from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID
from .base_entities import CodeBlock

# CodeBlock model is already defined in base_entities.py
# This file can contain additional CodeBlock-specific functionality if needed

class CodeBlockCreate(BaseModel):
    language: str
    code: str
    description: str
    textbook_content_id: UUID

class CodeBlockUpdate(BaseModel):
    language: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None