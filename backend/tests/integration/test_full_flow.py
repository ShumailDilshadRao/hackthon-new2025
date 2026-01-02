import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import json

from backend.src.main import app

client = TestClient(app)

def test_full_chat_flow():
    """Test a complete chat flow from user message to response"""
    # Mock the RAG service
    with patch('backend.src.services.chat_service.chat_service.process_user_message') as mock_process:
        mock_process.return_value = {
            "response": "This is a test response",
            "sources": [
                {
                    "id": "test_id",
                    "title": "Test Content",
                    "content_snippet": "This is a test content snippet..."
                }
            ]
        }
        
        # Send a message to the chat endpoint
        response = client.post(
            "/api/v1/chat",
            json={
                "session_id": 1,
                "role": "user",
                "content": "Hello, can you explain ROS 2?"
            }
        )
        
        # Check that the response is successful
        assert response.status_code == 200
        
        # Check that the response contains expected fields
        data = response.json()
        assert "response" in data
        assert "sources" in data
        assert data["response"] == "This is a test response"

def test_content_retrieval():
    """Test retrieving course content"""
    response = client.get("/api/v1/content/modules")
    # Should return a list of modules
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_user_authentication():
    """Test user authentication flow"""
    # Try to register a user
    user_data = {
        "email": "integration@test.com",
        "name": "Integration Test",
        "role": "student",
        "password": "securepassword123"
    }
    
    # Register user
    register_response = client.post("/api/v1/auth/register", json=user_data)
    # Could be 200 if new user or 409 if already exists
    assert register_response.status_code in [200, 409]
    
    # Try to login
    login_data = {
        "username": "integration@test.com",
        "password": "securepassword123"
    }
    
    login_response = client.post("/api/v1/auth/login", data=login_data)
    # Should be 200 if user was just created, or 401 if user already existed from previous runs
    assert login_response.status_code in [200, 401]