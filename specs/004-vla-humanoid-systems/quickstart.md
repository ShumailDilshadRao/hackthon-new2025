# Quickstart Guide: Physical AI & Humanoid Robotics Course Platform

## Overview
This guide provides instructions for setting up and running the Physical AI & Humanoid Robotics Course Platform with AI tutoring capabilities.

## Prerequisites
- Node.js 18+ (for Docusaurus frontend)
- Python 3.11+ (for FastAPI backend)
- Docker and Docker Compose (for local development)
- OpenAI API key
- Qdrant Cloud account and API key
- Git

## Repository Structure
```
hackathon-new/
├── backend/                 # FastAPI backend services
│   ├── src/
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   └── api/            # API endpoints
│   └── requirements.txt
├── frontend/               # Docusaurus documentation site
│   ├── docusaurus/
│   │   ├── docs/           # Course content
│   │   ├── src/            # Custom components
│   │   └── static/         # Static assets
│   └── package.json
├── courses/                # Course content in Markdown
│   ├── module-1-ros2-humanoid/
│   ├── module-2-digital-twin/
│   ├── module-3-ai-robot-brain/
│   └── module-4-vla/
└── specs/                  # Feature specifications
    └── 004-vla-humanoid-systems/
```

## Setting Up the Backend (FastAPI)

### 1. Navigate to the backend directory
```bash
cd backend
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the backend directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_api_key
DATABASE_URL=postgresql://user:password@localhost/dbname
SECRET_KEY=your_secret_key_for_auth
```

### 5. Run the backend server
```bash
cd src
uvicorn main:app --reload --port 8000
```

The backend will be available at `http://localhost:8000`.

## Setting Up the Frontend (Docusaurus)

### 1. Navigate to the frontend directory
```bash
cd frontend/docusaurus
```

### 2. Install dependencies
```bash
npm install
```

### 3. Set up environment variables
Create a `.env` file in the docusaurus directory:
```env
REACT_APP_BACKEND_URL=http://localhost:8000
REACT_APP_OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run the development server
```bash
npm start
```

The frontend will be available at `http://localhost:3000`.

## Adding Course Content

### 1. Content Structure
Course content is organized in the `courses/` directory:
```
courses/
├── module-1-ros2-humanoid/
│   ├── chapter-1-ros2-architecture.md
│   ├── chapter-2-python-ai-agents.md
│   └── chapter-3-urdf-modeling.md
├── module-2-digital-twin/
│   ├── chapter-1-gazebo-physics.md
│   ├── chapter-2-unity-hri.md
│   └── chapter-3-sensor-simulation.md
├── module-3-ai-robot-brain/
│   ├── chapter-1-isaac-sim.md
│   ├── chapter-2-isaac-perception.md
│   └── chapter-3-nav2-navigation.md
└── module-4-vla/
    ├── chapter-1-voice-to-action.md
    ├── chapter-2-language-planning.md
    └── chapter-3-end-to-end-system.md
```

### 2. Content Format
Each chapter file follows this format:
```markdown
---
title: Chapter Title
description: Brief description of the chapter
sidebar_position: 1
---

# Chapter Title

## Learning Objectives
- Objective 1
- Objective 2

## Introduction
Chapter content goes here...

## Section Title
More content...

## Summary
Key takeaways from the chapter.
```

## Populating the Vector Database

### 1. Run the content indexing script
```bash
cd backend/src
python -m services.index_content
```

This script will:
- Read all course content from the `courses/` directory
- Generate vector embeddings using OpenAI
- Store the embeddings in Qdrant Cloud
- Create metadata associations for RAG functionality

## Running Tests

### Backend Tests
```bash
cd backend
python -m pytest tests/
```

### Frontend Tests
```bash
cd frontend/docusaurus
npm test
```

## Building for Production

### Backend
```bash
cd backend
pip install -r requirements.txt
```

### Frontend
```bash
cd frontend/docusaurus
npm run build
```

## Deployment

### Frontend (Docusaurus)
Docusaurus builds can be deployed to GitHub Pages, Netlify, or Vercel:
```bash
npm run build
# The build output is in the build/ directory
```

### Backend (FastAPI)
The backend can be containerized with Docker:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY src/ .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## API Endpoints

### Chat Service
- `POST /api/v1/chat`: Start or continue a chat session
- `GET /api/v1/chat/{session_id}`: Get chat history
- `POST /api/v1/chat/{session_id}/message`: Add a message to chat

### Content Service
- `GET /api/v1/content/modules`: Get all course modules
- `GET /api/v1/content/modules/{module_id}/chapters`: Get chapters for a module
- `GET /api/v1/content/chapters/{chapter_id}`: Get specific chapter content

### Authentication Service
- `POST /api/v1/auth/register`: Register a new user
- `POST /api/v1/auth/login`: Authenticate user
- `GET /api/v1/auth/profile`: Get user profile

## Troubleshooting

### Common Issues

1. **Backend not connecting to Qdrant**
   - Verify your Qdrant URL and API key in the environment variables
   - Check that your Qdrant Cloud instance is running

2. **OpenAI API errors**
   - Verify your OpenAI API key is correct
   - Check that your OpenAI account has sufficient credits

3. **Frontend can't connect to backend**
   - Ensure both services are running
   - Check that the backend URL in frontend environment variables is correct

4. **Content not showing in Docusaurus**
   - Verify that content files are in the correct directory structure
   - Check that content files follow the required format