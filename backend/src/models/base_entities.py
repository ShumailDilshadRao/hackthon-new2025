from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID, uuid4

class TextbookContent(BaseModel):
    id: UUID
    title: str
    content: str
    part: str
    week: int
    prerequisites: List[str] = []
    learning_objectives: List[str] = []
    embedded_code: List['CodeBlock'] = []
    diagrams: List['Diagram'] = []
    created_at: datetime
    updated_at: datetime
    version: str

    class Config:
        from_attributes = True

class CodeBlock(BaseModel):
    id: UUID
    language: str
    code: str
    description: str
    textbook_content_id: UUID

    class Config:
        from_attributes = True

class Diagram(BaseModel):
    id: UUID
    title: str
    description: str
    file_path: str
    textbook_content_id: UUID

    class Config:
        from_attributes = True

class UserQuery(BaseModel):
    id: UUID = None
    query_text: str
    user_id: Optional[UUID] = None
    timestamp: datetime = None
    source_context: List[str] = []
    session_id: Optional[str] = None

    class Config:
        from_attributes = True

class ChatResponse(BaseModel):
    id: UUID = None
    response_text: str
    query_id: UUID
    source_documents: List[str] = []
    confidence_score: float
    timestamp: datetime = None
    selected_text: Optional[str] = None

    class Config:
        from_attributes = True

class UserSession(BaseModel):
    id: UUID
    user_id: Optional[UUID] = None
    start_time: datetime
    end_time: Optional[datetime] = None
    current_position: str
    progress: float = 0.0
    completed_sections: List[str] = []

    class Config:
        from_attributes = True

class RoboticsComponent(BaseModel):
    id: UUID
    name: str
    type: str  # sensor, actuator, controller, algorithm
    description: str
    ros_package: Optional[str] = None
    parameters: List['Parameter'] = []
    textbook_content_id: UUID

    class Config:
        from_attributes = True

class Parameter(BaseModel):
    id: UUID
    name: str
    data_type: str  # int, float, string, bool
    default_value: str
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    description: str
    robotics_component_id: UUID

    class Config:
        from_attributes = True

# Update forward references
TextbookContent.update_forward_refs()