# Physical AI & Humanoid Robotics Textbook

This project implements a Physical AI & Humanoid Robotics textbook with an integrated RAG (Retrieval-Augmented Generation) chatbot. The system combines educational content with an AI assistant that can answer questions based on the textbook material.

## Features

- Interactive textbook with content organized by parts and weeks
- RAG chatbot that answers questions based on textbook content
- Support for querying about selected text
- Educational content on Physical AI, ROS 2, and humanoid robotics
- Simulation-to-real transfer concepts

## Architecture

The application follows a micro-frontend architecture with:

- **Frontend**: Docusaurus-based documentation site with integrated chatbot component
- **Backend**: FastAPI-based service for content management and RAG functionality
- **Database**: Qdrant Cloud for vector storage of textbook content
- **AI Service**: OpenAI API for RAG responses

## Setup

### Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- Git
- Access to OpenAI API (for RAG functionality)
- Access to Qdrant Cloud (for vector storage)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and configuration
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

## Running the Application

### Backend

```bash
cd backend
source venv/bin/activate  # Activate virtual environment
uvicorn src.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm start
```

The application will be available at `http://localhost:3000`.

## API Endpoints

### Textbook Content
- `GET /textbook/contents` - Retrieve all textbook content
- `GET /textbook/contents/{id}` - Retrieve specific content by ID

### Chat Functionality
- `POST /chat/query` - Submit a query to the RAG system
- `POST /chat/query-selected-text` - Query about selected text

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

## Contributing

We welcome contributions to this project! Please see our contributing guidelines for more information.

## License

This project is licensed under the MIT License.