from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
from .user import User
from .course_content import Chapter

Base = declarative_base()

class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String, nullable=False)  # Auto-generated from first query
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Boolean, nullable=False, default=True)

    # Relationships
    user = relationship("User")
    messages = relationship("ChatMessage", back_populates="session")

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("chat_sessions.id"), nullable=False)
    role = Column(String, nullable=False)  # 'user', 'assistant', 'system'
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    sources = Column(String)  # JSON string for source references
    token_count = Column(Integer)

    # Relationship
    session = relationship("ChatSession", back_populates="messages")

# Pydantic models for API
class ChatSessionBase(BaseModel):
    user_id: int
    title: str

class ChatSessionCreate(ChatSessionBase):
    pass

class ChatMessageBase(BaseModel):
    session_id: int
    role: str
    content: str

class ChatMessageCreate(ChatMessageBase):
    pass

class ChatMessageResponse(ChatMessageBase):
    id: int
    timestamp: datetime
    sources: Optional[str] = None
    token_count: Optional[int] = None

    class Config:
        from_attributes = True

class ChatSessionResponse(ChatSessionBase):
    id: int
    created_at: datetime
    updated_at: datetime
    is_active: bool
    messages: List[ChatMessageResponse] = []

    class Config:
        from_attributes = True