from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID, uuid4
from .base_entities import TextbookContent, CodeBlock, Diagram

# TextbookContent model is already defined in base_entities.py
# This file can contain additional TextbookContent-specific functionality if needed

class TextbookContentCreate(BaseModel):
    title: str
    content: str
    part: str
    week: int
    prerequisites: List[str] = []
    learning_objectives: List[str] = []
    embedded_code: List[CodeBlock] = []
    diagrams: List[Diagram] = []
    version: str = "1.0.0"

class TextbookContentUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    part: Optional[str] = None
    week: Optional[int] = None
    prerequisites: Optional[List[str]] = None
    learning_objectives: Optional[List[str]] = None
    embedded_code: Optional[List[CodeBlock]] = None
    diagrams: Optional[List[Diagram]] = None
    version: Optional[str] = None