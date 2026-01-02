# Data Model: Physical AI & Humanoid Robotics Course Book

## Overview
This document defines the data models for the Docusaurus-based educational platform with AI tutoring system for Physical AI & Humanoid Robotics.

## Core Entities

### User
**Description**: Represents a student or instructor using the platform
- id: UUID (Primary Key)
- email: String (Unique, Required)
- name: String (Required)
- role: Enum ['student', 'instructor', 'admin'] (Required)
- created_at: DateTime (Required)
- updated_at: DateTime (Required)
- preferences: JSON (Optional, e.g., accessibility settings, learning pace)

**Validation Rules**:
- Email must be valid email format
- Role must be one of the defined enum values
- Name must be 2-100 characters

### CourseModule
**Description**: Represents a major course module (e.g., ROS 2, Digital Twins, AI Robot Brain, VLA Systems)
- id: UUID (Primary Key)
- title: String (Required)
- description: Text (Required)
- module_number: Integer (Required, e.g., 1-4)
- estimated_duration_hours: Integer (Required)
- created_at: DateTime (Required)
- updated_at: DateTime (Required)
- prerequisites: Array of UUIDs (Optional, references other CourseModules)

**Validation Rules**:
- Title must be 5-100 characters
- Module number must be between 1 and 10
- Estimated duration must be positive

### Chapter
**Description**: Represents a chapter within a course module
- id: UUID (Primary Key)
- title: String (Required)
- content: Text (Required, Markdown format)
- chapter_number: Integer (Required within module)
- module_id: UUID (Foreign Key to CourseModule, Required)
- word_count: Integer (Required)
- estimated_reading_time_minutes: Integer (Required)
- created_at: DateTime (Required)
- updated_at: DateTime (Required)

**Validation Rules**:
- Title must be 5-100 characters
- Chapter number must be positive
- Word count must be non-negative
- Estimated reading time must be positive

### LearningObjective
**Description**: Represents a specific learning objective within a chapter
- id: UUID (Primary Key)
- description: Text (Required)
- chapter_id: UUID (Foreign Key to Chapter, Required)
- bloom_level: Enum ['remember', 'understand', 'apply', 'analyze', 'evaluate', 'create'] (Required)
- created_at: DateTime (Required)
- updated_at: DateTime (Required)

**Validation Rules**:
- Bloom level must be one of the defined enum values

### Quiz
**Description**: Represents a quiz associated with a chapter or module
- id: UUID (Primary Key)
- title: String (Required)
- description: Text (Optional)
- chapter_id: UUID (Foreign Key to Chapter, Optional if module-level)
- module_id: UUID (Foreign Key to CourseModule, Optional if chapter-level)
- questions: Array of QuizQuestion objects (Required)
- created_at: DateTime (Required)
- updated_at: DateTime (Required)

**Validation Rules**:
- Must be associated with either a chapter or module (not both)
- Must have at least one question

### QuizQuestion
**Description**: Represents a single question within a quiz
- id: UUID (Primary Key)
- question_text: Text (Required)
- question_type: Enum ['multiple_choice', 'true_false', 'short_answer', 'essay'] (Required)
- options: Array of strings (Required for multiple choice)
- correct_answer: String or Array (Required)
- explanation: Text (Optional)
- difficulty: Enum ['easy', 'medium', 'hard'] (Required)

**Validation Rules**:
- For multiple choice, options must be provided
- Correct answer must match one of the options for multiple choice questions

### UserProgress
**Description**: Tracks a user's progress through the course
- id: UUID (Primary Key)
- user_id: UUID (Foreign Key to User, Required)
- chapter_id: UUID (Foreign Key to Chapter, Required)
- status: Enum ['not_started', 'in_progress', 'completed'] (Required)
- completion_percentage: Float (Required, 0.0 to 100.0)
- time_spent_seconds: Integer (Required)
- last_accessed_at: DateTime (Required)
- quiz_scores: Array of objects (Optional, {quiz_id, score, completed_at})
- created_at: DateTime (Required)
- updated_at: DateTime (Required)

**Validation Rules**:
- Completion percentage must be between 0.0 and 100.0
- Status must be one of the defined enum values

### ChatSession
**Description**: Represents a conversation session between a user and the AI tutor
- id: UUID (Primary Key)
- user_id: UUID (Foreign Key to User, Required)
- title: String (Required, auto-generated from first query)
- created_at: DateTime (Required)
- updated_at: DateTime (Required)
- is_active: Boolean (Required, default: true)

### ChatMessage
**Description**: Represents a single message in a chat session
- id: UUID (Primary Key)
- session_id: UUID (Foreign Key to ChatSession, Required)
- role: Enum ['user', 'assistant', 'system'] (Required)
- content: Text (Required)
- timestamp: DateTime (Required)
- sources: Array of objects (Optional, {chapter_id, page_number, snippet})
- token_count: Integer (Optional)

**Validation Rules**:
- Role must be one of the defined enum values

### CourseContentVector
**Description**: Represents vector embeddings of course content for RAG functionality
- id: UUID (Primary Key)
- content_id: UUID (Reference to Chapter or specific content block, Required)
- content_type: Enum ['chapter', 'section', 'paragraph', 'code_block'] (Required)
- content_text: Text (Required)
- embedding: Array of floats (Required, vector representation)
- metadata: JSON (Optional, e.g., {module_id, chapter_id, section_title})
- created_at: DateTime (Required)

**Validation Rules**:
- Embedding must have consistent dimensions
- Content type must be one of the defined enum values

## Relationships

### CourseModule → Chapter
- One-to-Many relationship
- A CourseModule contains multiple Chapters
- Foreign key: chapter.module_id → coursemodule.id

### Chapter → LearningObjective
- One-to-Many relationship
- A Chapter contains multiple LearningObjectives
- Foreign key: learningobjective.chapter_id → chapter.id

### Chapter → Quiz
- One-to-Many relationship
- A Chapter may have multiple associated Quizzes
- Foreign key: quiz.chapter_id → chapter.id

### User → UserProgress
- One-to-Many relationship
- A User has progress records for multiple Chapters
- Foreign key: userprogress.user_id → user.id

### Chapter → UserProgress
- One-to-Many relationship
- A Chapter has progress records for multiple Users
- Foreign key: userprogress.chapter_id → chapter.id

### User → ChatSession
- One-to-Many relationship
- A User has multiple ChatSessions
- Foreign key: chatsession.user_id → user.id

### ChatSession → ChatMessage
- One-to-Many relationship
- A ChatSession contains multiple ChatMessages
- Foreign key: chatmessage.session_id → chatsession.id

### CourseModule → CourseModule (Prerequisites)
- Many-to-Many relationship (self-referencing)
- A CourseModule may have multiple prerequisites
- Implemented via prerequisites array in CourseModule

## State Transitions

### UserProgress Status Transitions
- not_started → in_progress (when user starts reading)
- in_progress → completed (when user completes chapter)
- completed → in_progress (if user returns to review)

### ChatSession Active Status
- active (default when created)
- inactive (when session is ended by user or timeout)