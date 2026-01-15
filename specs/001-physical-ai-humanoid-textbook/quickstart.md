# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Overview

This guide provides a quick introduction to setting up and using the Physical AI & Humanoid Robotics Textbook with RAG chatbot. It covers the essential steps to get started with the educational platform.

## Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- Git
- Access to OpenAI API (for RAG functionality)
- Access to Qdrant Cloud (for vector storage)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/physical-ai-textbook.git
cd physical-ai-textbook
```

### 2. Set Up the Backend (FastAPI)

```bash
# Navigate to the backend directory
cd backend

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys and configuration
```

### 3. Set Up the Frontend (Docusaurus)

```bash
# Navigate to the frontend directory
cd frontend

# Install dependencies
npm install

# Set up environment variables if needed
cp .env.example .env
```

### 4. Configure the RAG System

```bash
# In the backend directory, set up the vector database connection
# Configure Qdrant Cloud settings in your .env file
export QDRANT_HOST=your-qdrant-host
export QDRANT_API_KEY=your-qdrant-api-key
export OPENAI_API_KEY=your-openai-api-key
```

## Running the Application

### 1. Start the Backend

```bash
# In the backend directory
source venv/bin/activate  # Activate virtual environment
uvicorn main:app --reload --port 8000
```

### 2. Start the Frontend

```bash
# In the frontend directory
npm start
```

The application will be available at `http://localhost:3000`.

## Using the Textbook

### Browsing Content

1. Navigate to the main page to see the table of contents
2. Select a chapter or section to read
3. Use the navigation sidebar to move between sections

### Using the RAG Chatbot

1. Type your question in the chat interface
2. Or select text in the textbook and click "Ask about selected text"
3. The RAG system will search the textbook content and provide an answer
4. Responses will include source references

### Simulation Integration

1. Navigate to simulation sections in the textbook
2. Follow the instructions to launch ROS 2 simulations
3. Use the provided code examples in your ROS 2 environment

## Development Workflow

### Adding New Content

1. Create new markdown files in the `docs/` directory
2. Follow the existing content structure
3. Include learning objectives and prerequisites
4. Add diagrams and code examples as needed
5. Update the sidebar configuration in `sidebar.js`

### Running Tests

```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test

# End-to-end tests
npm run test:e2e
```

### Building for Production

```bash
# Build the frontend
cd frontend
npm run build

# The built files will be in the build/ directory
```

## Troubleshooting

### Common Issues

- **Backend not connecting to Qdrant**: Verify your API keys and network connectivity
- **Frontend not loading**: Check that the backend is running and accessible
- **RAG responses taking too long**: Verify your OpenAI API key and rate limits

### Getting Help

- Check the full documentation in the textbook
- Open an issue in the GitHub repository
- Contact the development team via the support channels