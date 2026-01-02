# Physical AI & Humanoid Robotics Course Platform

This repository contains the implementation of an educational platform for Physical AI & Humanoid Robotics, featuring comprehensive course content across 4 modules and an AI-powered tutoring system.

## Project Structure

```
hackathon-new/
├── backend/                 # FastAPI backend services
│   ├── src/
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic (RAG, chat, content)
│   │   ├── api/            # API endpoints (v1)
│   │   └── main.py         # Application entry point
│   ├── requirements.txt    # Python dependencies
│   └── tests/              # Unit, integration, and contract tests
├── frontend/               # Docusaurus documentation site
│   └── docusaurus/         # Docusaurus application
│       ├── docs/           # Course content (4 modules)
│       ├── src/            # Custom components
│       ├── static/         # Static assets
│       ├── docusaurus.config.js
│       └── package.json
├── courses/                # Raw course content in Markdown
│   ├── module-1-ros2-humanoid/
│   ├── module-2-digital-twin/
│   ├── module-3-ai-robot-brain/
│   └── module-4-vla/
└── specs/                  # Feature specifications
    └── 004-vla-humanoid-systems/
```

## Modules

The course is organized into 4 comprehensive modules:

1. **Module 1: ROS 2 - The Robotic Nervous System**
   - ROS 2 architecture for humanoid robots
   - Python AI agents with rclpy
   - Humanoid modeling with URDF

2. **Module 2: Digital Twins - Gazebo & Unity**
   - Physics simulation with Gazebo
   - High-fidelity simulation with Unity
   - Sensor simulation

3. **Module 3: AI-Robot Brain - NVIDIA Isaac**
   - Isaac Sim & synthetic data
   - Isaac ROS & accelerated perception
   - Navigation with Nav2

4. **Module 4: Vision-Language-Action (VLA) Systems**
   - Voice-to-action pipelines
   - Language-driven planning
   - Capstone autonomous humanoid project

## Technology Stack

- **Frontend**: Docusaurus v3.0 (React-based documentation site)
- **Backend**: FastAPI (Python 3.11) with async support
- **Vector Database**: Qdrant Cloud for RAG functionality
- **AI Integration**: OpenAI API for tutoring capabilities
- **Database**: PostgreSQL (Neon Serverless) for metadata
- **Deployment**: GitHub Pages (frontend), Cloud platform (backend)

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables in a `.env` file:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   QDRANT_URL=your_qdrant_cloud_url
   QDRANT_API_KEY=your_qdrant_api_key
   DATABASE_URL=postgresql://user:password@localhost/dbname
   SECRET_KEY=your_secret_key_for_auth
   ```

5. Run the backend server:
   ```bash
   cd src
   uvicorn main:app --reload --port 8000
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend/docusaurus
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm start
   ```

## API Endpoints

The backend provides the following API endpoints:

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

## Testing

The project includes comprehensive tests:

- **Unit Tests**: Test individual components and functions
- **Integration Tests**: Test component interactions and workflows
- **Contract Tests**: Verify API contract compliance

To run tests:
```bash
cd backend
python -m pytest tests/
```

## Features

- **AI-Powered Tutoring**: Students can ask questions and receive context-aware responses based on course content
- **Comprehensive Course Content**: 4 modules with 3 chapters each, totaling 6,000-8,000 words per module
- **Search Functionality**: Full-text search across all course content
- **Progress Tracking**: Track student progress through modules and chapters
- **Responsive Design**: Works on desktop and mobile devices

## Architecture

The system follows a microservice architecture with clear separation of concerns:

- **Frontend**: Docusaurus-based documentation site with embedded chat components
- **Backend**: FastAPI services handling authentication, content management, and AI interactions
- **Vector Store**: Qdrant Cloud for efficient retrieval of course content
- **AI Service**: OpenAI API for generating context-aware responses

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.