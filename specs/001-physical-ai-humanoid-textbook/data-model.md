# Data Model: Physical AI & Humanoid Robotics Textbook

## Overview

This document defines the data models for the Physical AI & Humanoid Robotics Textbook with RAG chatbot. It includes entities for educational content, user interactions, and robotics-specific data structures.

## Core Entities

### 1. TextbookContent
- **Purpose**: Represents the educational content of the textbook
- **Fields**:
  - id: UUID (primary key)
  - title: string (chapter/section title)
  - content: string (markdown content)
  - part: string (e.g., "Part I: Physical AI Foundations")
  - week: integer (e.g., 1-13 for course weeks)
  - prerequisites: [string] (list of prerequisite concepts)
  - learning_objectives: [string] (list of learning objectives)
  - embedded_code: [CodeBlock] (optional code examples)
  - diagrams: [Diagram] (optional diagrams and figures)
  - created_at: timestamp
  - updated_at: timestamp
  - version: string (for content versioning)

### 2. CodeBlock
- **Purpose**: Represents code examples in the textbook
- **Fields**:
  - id: UUID (primary key)
  - language: string (e.g., "python", "cpp", "bash")
  - code: string (the actual code)
  - description: string (explanation of the code)
  - textbook_content_id: UUID (foreign key to TextbookContent)
  - created_at: timestamp

### 3. Diagram
- **Purpose**: Represents diagrams and figures in the textbook
- **Fields**:
  - id: UUID (primary key)
  - title: string (diagram title)
  - description: string (explanation of the diagram)
  - file_path: string (path to the diagram file)
  - textbook_content_id: UUID (foreign key to TextbookContent)
  - created_at: timestamp

### 4. UserQuery
- **Purpose**: Represents user queries to the RAG chatbot
- **Fields**:
  - id: UUID (primary key)
  - query_text: string (the user's question)
  - user_id: UUID (optional, for tracking user history)
  - timestamp: timestamp
  - source_context: [string] (content IDs that were referenced)
  - session_id: string (for tracking conversation context)

### 5. ChatResponse
- **Purpose**: Represents responses from the RAG chatbot
- **Fields**:
  - id: UUID (primary key)
  - response_text: string (the chatbot's response)
  - query_id: UUID (foreign key to UserQuery)
  - source_documents: [string] (references to source content)
  - confidence_score: float (0.0-1.0)
  - timestamp: timestamp
  - selected_text: string (if the query was based on selected text)

### 6. UserSession
- **Purpose**: Represents a user's session with the textbook
- **Fields**:
  - id: UUID (primary key)
  - user_id: UUID (optional, for registered users)
  - start_time: timestamp
  - end_time: timestamp (nullable)
  - current_position: string (current chapter/section)
  - progress: float (0.0-1.0)
  - completed_sections: [string] (list of completed section IDs)

### 7. RoboticsComponent
- **Purpose**: Represents specific robotics components mentioned in the textbook
- **Fields**:
  - id: UUID (primary key)
  - name: string (component name)
  - type: string (e.g., "sensor", "actuator", "controller", "algorithm")
  - description: string (explanation of the component)
  - ros_package: string (ROS 2 package name, if applicable)
  - parameters: [Parameter] (list of parameters for the component)
  - textbook_content_id: UUID (foreign key to TextbookContent)

### 8. Parameter
- **Purpose**: Represents parameters for robotics components
- **Fields**:
  - id: UUID (primary key)
  - name: string (parameter name)
  - data_type: string (e.g., "int", "float", "string", "bool")
  - default_value: string (string representation of default)
  - min_value: float (optional, for numeric types)
  - max_value: float (optional, for numeric types)
  - description: string (explanation of the parameter)
  - robotics_component_id: UUID (foreign key to RoboticsComponent)

## Relationships

1. **TextbookContent** → **CodeBlock** (one-to-many)
   - A textbook section can have multiple code examples

2. **TextbookContent** → **Diagram** (one-to-many)
   - A textbook section can have multiple diagrams

3. **UserQuery** → **ChatResponse** (one-to-one)
   - Each query generates one response

4. **UserSession** → **UserQuery** (one-to-many)
   - A session can contain multiple queries

5. **TextbookContent** → **RoboticsComponent** (one-to-many)
   - A textbook section can describe multiple robotics components

6. **RoboticsComponent** → **Parameter** (one-to-many)
   - A robotics component can have multiple parameters

## Validation Rules

1. **TextbookContent**:
   - title and content must not be empty
   - week must be between 1 and 13
   - version must follow semantic versioning

2. **CodeBlock**:
   - language must be a supported language
   - code must not be empty

3. **UserQuery**:
   - query_text must not exceed 1000 characters
   - timestamp must be current or past

4. **ChatResponse**:
   - response_text must not be empty
   - confidence_score must be between 0.0 and 1.0

5. **RoboticsComponent**:
   - name must be unique within the system
   - type must be one of the allowed values