from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID, uuid4
from .base_entities import UserQuery

# UserQuery model is already defined in base_entities.py
# This file can contain additional UserQuery-specific functionality if needed

class UserQueryCreate(BaseModel):
    query_text: str
    user_id: Optional[UUID] = None
    session_id: Optional[str] = None

class UserQueryUpdate(BaseModel):
    query_text: Optional[str] = None
    user_id: Optional[UUID] = None
    session_id: Optional[str] = None