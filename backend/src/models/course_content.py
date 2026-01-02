from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
import enum
from .user import User

Base = declarative_base()

class CourseModule(Base):
    __tablename__ = "course_modules"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    module_number = Column(Integer, nullable=False)
    estimated_duration_hours = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    prerequisites = Column(String)  # JSON string for prerequisite module IDs

class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)  # Markdown content
    chapter_number = Column(Integer, nullable=False)
    module_id = Column(Integer, ForeignKey("course_modules.id"), nullable=False)
    word_count = Column(Integer, nullable=False)
    estimated_reading_time_minutes = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationship
    module = relationship("CourseModule", back_populates="chapters")

# Relationship back-population
CourseModule.chapters = relationship("Chapter", order_by=Chapter.chapter_number, back_populates="module")

class LearningObjective(Base):
    __tablename__ = "learning_objectives"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(Text, nullable=False)
    chapter_id = Column(Integer, ForeignKey("chapters.id"), nullable=False)
    bloom_level = Column(String, nullable=False)  # Enum for bloom's taxonomy
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationship
    chapter = relationship("Chapter", back_populates="learning_objectives")

Chapter.learning_objectives = relationship("LearningObjective", back_populates="chapter")

class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    chapter_id = Column(Integer, ForeignKey("chapters.id"), nullable=False)
    status = Column(String, nullable=False)  # Enum: not_started, in_progress, completed
    completion_percentage = Column(Float, nullable=False)  # 0.0 to 100.0
    time_spent_seconds = Column(Integer, nullable=False)
    last_accessed_at = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    user = relationship("User")
    chapter = relationship("Chapter")

# Pydantic models for API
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

# Forward reference for ChapterResponse
LearningObjectiveResponse.update_forward_refs()