# This file consolidates all Pydantic schemas that were defined in the model files
# This helps avoid circular imports between models and API routes

from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
import enum

class UserRole(str, enum.Enum):
    student = "student"
    instructor = "instructor"
    admin = "admin"

# User schemas
class UserBase(BaseModel):
    email: str
    name: str
    role: UserRole

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[UserRole] = None
    preferences: Optional[str] = None

class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Course module schemas
class CourseModuleBase(BaseModel):
    title: str
    description: str
    module_number: int
    estimated_duration_hours: int

class CourseModuleCreate(CourseModuleBase):
    pass

class CourseModuleResponse(CourseModuleBase):
    id: int
    created_at: datetime
    updated_at: datetime
    prerequisites: Optional[str] = None

    class Config:
        from_attributes = True

# Learning objective schemas
class LearningObjectiveBase(BaseModel):
    description: str
    chapter_id: int
    bloom_level: str

class LearningObjectiveCreate(LearningObjectiveBase):
    pass

class LearningObjectiveResponse(LearningObjectiveBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Chapter schemas
class ChapterBase(BaseModel):
    title: str
    content: str
    chapter_number: int
    module_id: int
    word_count: int
    estimated_reading_time_minutes: int

class ChapterCreate(ChapterBase):
    pass

class ChapterResponse(ChapterBase):
    id: int
    created_at: datetime
    updated_at: datetime
    learning_objectives: List['LearningObjectiveResponse'] = []

    class Config:
        from_attributes = True

# Forward reference for ChapterResponse
LearningObjectiveResponse.update_forward_refs()

# User progress schemas
class UserProgressBase(BaseModel):
    user_id: int
    chapter_id: int
    status: str
    completion_percentage: float
    time_spent_seconds: int

class UserProgressCreate(UserProgressBase):
    pass

class UserProgressUpdate(BaseModel):
    status: Optional[str] = None
    completion_percentage: Optional[float] = None
    time_spent_seconds: Optional[int] = None

class UserProgressResponse(UserProgressBase):
    id: int
    created_at: datetime
    updated_at: datetime
    last_accessed_at: datetime

    class Config:
        from_attributes = True

# Chat session schemas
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