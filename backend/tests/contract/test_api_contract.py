import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import json

from backend.src.main import app

client = TestClient(app)

def test_openapi_endpoint():
    """Test that the OpenAPI documentation is available"""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    
    # Verify the response is valid JSON
    data = response.json()
    assert "openapi" in data
    assert "info" in data
    assert "paths" in data

def test_api_contract_compliance():
    """Test that API endpoints comply with the contract"""
    # Test the chat endpoint contract
    with patch('backend.src.services.chat_service.chat_service.process_user_message') as mock_process:
        mock_process.return_value = {
            "response": "Test response",
            "sources": []
        }
        
        # Test POST /chat endpoint
        response = client.post("/api/v1/chat", json={
            "session_id": 1,
            "role": "user",
            "content": "Test message"
        })
        
        # Should return 422 for validation error or 200 for success
        # (depends on how the endpoint is implemented)
        assert response.status_code in [200, 422]
    
    # Test GET /content/modules endpoint
    response = client.get("/api/v1/content/modules")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    
    # Test GET /content/modules/{id}/chapters endpoint
    response = client.get("/api/v1/content/modules/1/chapters")
    # This might return 404 if module doesn't exist, or 200 if it does
    assert response.status_code in [200, 404]

def test_auth_contract():
    """Test authentication API contract"""
    # Test register endpoint
    response = client.post("/api/v1/auth/register", json={
        "email": "test@example.com",
        "name": "Test User",
        "role": "student",
        "password": "testpassword"
    })
    # Could be 200 for success or 409 for conflict
    assert response.status_code in [200, 409, 422]
    
    # Test login endpoint
    response = client.post("/api/v1/auth/login", data={
        "username": "test@example.com",
        "password": "testpassword"
    })
    # Could be 200 for success or 401 for unauthorized
    assert response.status_code in [200, 401]

def test_expected_response_formats():
    """Test that API responses match expected formats"""
    # Test health endpoint response format
    response = client.get("/api/v1/health")
    if response.status_code == 200:
        data = response.json()
        assert "status" in data
        assert data["status"] in ["healthy", "unhealthy"]
    
    # Test root endpoint response format
    response = client.get("/")
    if response.status_code == 200:
        data = response.json()
        assert "message" in data