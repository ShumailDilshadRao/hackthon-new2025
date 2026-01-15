# Physical AI & Humanoid Robotics Textbook - Documentation

## Overview

This project implements a Physical AI & Humanoid Robotics textbook with an integrated RAG (Retrieval-Augmented Generation) chatbot. The system combines educational content with an AI assistant that can answer questions based on the textbook material.

## Architecture

The application follows a micro-frontend architecture with:

- **Frontend**: Docusaurus-based documentation site with integrated chatbot component
- **Backend**: FastAPI-based service for content management and RAG functionality
- **Database**: Qdrant Cloud for vector storage of textbook content
- **AI Service**: OpenAI API for RAG responses

## Key Features

### 1. Textbook Content Management
- Organized by parts and weeks
- Includes code examples and diagrams
- Learning objectives and prerequisites

### 2. RAG Chatbot
- Answers questions based on textbook content
- Can respond to queries about selected text
- Provides source references for responses

### 3. Safety & Reliability
- Comprehensive logging with safety monitoring
- Input validation and error handling
- Hierarchical control patterns

## Implementation Principles

### Embodied Intelligence
- Intelligence emerges from physical embodiment, sensorimotor loops, and real-world constraints
- Implemented through robotics-focused content and simulation-to-real transfer capabilities

### High-Fidelity Simulation
- Prioritizes simulation-first workflows with domain randomization
- Implemented through Gazebo and NVIDIA Isaac integration

### Humanoid Control Systems
- Implements hierarchical control with mathematical rigor
- Through ROS 2 architecture and control system examples

### ROS 2 Reliability
- Follows production-grade ROS 2 practices with QoS and lifecycle nodes
- Through ROS 2 Humble Hawksbill integration

### Safety by Design
- Integrates safety considerations at every level of the implementation
- With safety-first design principles and educational content on safety

## API Endpoints

### Textbook Content
- `GET /textbook/contents` - Retrieve all textbook content
- `GET /textbook/contents/{id}` - Retrieve specific content by ID

### Chat Functionality
- `POST /chat/query` - Submit a query to the RAG system
- `POST /chat/query-selected-text` - Query about selected text

## Setup Instructions

See [Quickstart Guide](quickstart.md) for detailed setup instructions.

## Development

### Adding New Content
1. Create new markdown files in the `docs/` directory
2. Follow the existing content structure
3. Include learning objectives and prerequisites
4. Add diagrams and code examples as needed
5. Update the sidebar configuration in `frontend/sidebars.js`

### Running Tests
```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test
```

## Security Considerations

- API keys should be stored in environment variables
- Input validation is performed on all endpoints
- Comprehensive logging includes safety monitoring
- Rate limiting should be implemented in production