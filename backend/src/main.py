from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import textbook, chat
from .logging_config import setup_logging
from .security import add_security_headers
import os

# Setup logging
setup_logging(
    log_level=os.getenv("LOG_LEVEL", "INFO"),
    log_file=os.path.join("logs", "app.log")
)

# Create FastAPI app
app = FastAPI(
    title="Physical AI & Humanoid Robotics Textbook API",
    description="API for the Physical AI & Humanoid Robotics Textbook with RAG chatbot functionality",
    version="1.0.0"
)

# Add security headers
add_security_headers(app)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(textbook.router, prefix="/textbook", tags=["textbook"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Physical AI & Humanoid Robotics Textbook API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}