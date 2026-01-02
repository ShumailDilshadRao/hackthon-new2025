import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from unittest.mock import patch, MagicMock

from backend.src.main import app
from backend.src import crud, models, schemas
from backend.src.database import Base

# Create a test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)

client = TestClient(app)

def test_read_root():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "Physical AI & Humanoid Robotics Course Platform API" in response.json()["message"]

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

@patch('backend.src.crud.get_users')
def test_get_users(mock_get_users):
    """Test getting users"""
    mock_get_users.return_value = []
    response = client.get("/api/v1/users")
    assert response.status_code == 200

def test_create_user():
    """Test creating a user"""
    user_data = {
        "email": "test@example.com",
        "name": "Test User",
        "role": "student",
        "password": "testpassword123"
    }
    response = client.post("/api/v1/auth/register", json=user_data)
    # This might fail if email already exists, which is expected behavior
    assert response.status_code in [200, 409]  # 409 if user already exists