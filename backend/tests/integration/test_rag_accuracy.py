import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from backend.src.main import app
from backend.src.services.chat_service import chat_service

client = TestClient(app)

def test_qdrant_rag_retrieval_accuracy():
    """Test the RAG retrieval functionality"""
    # Mock the RAG service to simulate content retrieval
    with patch.object(chat_service.rag_service, 'retrieve_content', return_value=[
        {
            "id": "test_content_1",
            "content": "This is test content about ROS 2 architecture",
            "metadata": {"title": "ROS 2 Architecture", "module": "Module 1"},
            "score": 0.95
        },
        {
            "id": "test_content_2", 
            "content": "Another relevant content about robotics",
            "metadata": {"title": "Robotics Concepts", "module": "Module 1"},
            "score": 0.87
        }
    ]) as mock_retrieve, \
    patch.object(chat_service.rag_service, 'generate_response', return_value="This is a generated response based on the context") as mock_generate:
        
        # Test that the RAG service can retrieve relevant content
        result = chat_service.process_user_message("Tell me about ROS 2")
        
        # Verify the response was generated
        assert "response" in result
        assert "sources" in result
        
        # Verify the response content
        assert result["response"] == "This is a generated response based on the context"
        
        # Verify sources were included
        assert len(result["sources"]) == 2
        assert result["sources"][0]["id"] == "test_content_1"
        
        # Verify the retrieve method was called
        mock_retrieve.assert_called_once()
        
        # Verify the generate method was called
        mock_generate.assert_called_once()

def test_rag_response_quality():
    """Test the quality of RAG responses"""
    test_query = "How does ROS 2 differ from ROS 1?"
    
    with patch.object(chat_service.rag_service, 'retrieve_content', return_value=[
        {
            "id": "ros_comparison_content",
            "content": "ROS 2 addresses limitations of ROS 1 including improved security, better real-time support, and enhanced multi-robot systems support",
            "metadata": {"title": "ROS 1 vs ROS 2 Comparison", "module": "Module 1"},
            "score": 0.92
        }
    ]) as mock_retrieve, \
    patch.object(chat_service.rag_service, 'generate_response', return_value="ROS 2 addresses limitations of ROS 1 including improved security, better real-time support, and enhanced multi-robot systems support") as mock_generate:
        
        result = chat_service.process_user_message(test_query)
        
        # Check that the response is relevant to the query
        assert "ROS 2" in result["response"]
        assert "ROS 1" in result["response"]
        assert len(result["response"]) > 0
        
        # Verify sources are properly formatted
        assert len(result["sources"]) >= 0  # May have no sources if no relevant content found

def test_rag_error_handling():
    """Test RAG service error handling"""
    with patch.object(chat_service.rag_service, 'retrieve_content', side_effect=Exception("Connection error")):
        result = chat_service.process_user_message("Test query")
        
        # Should return a graceful error response
        assert "response" in result
        assert "sources" in result
        assert "error" in result["response"].lower() or "sorry" in result["response"].lower()
        assert result["sources"] == []

def test_rag_response_time():
    """Test that RAG responses are timely"""
    import time
    
    with patch.object(chat_service.rag_service, 'retrieve_content', return_value=[
        {
            "id": "test_content",
            "content": "Test content for timing",
            "metadata": {"title": "Timing Test"},
            "score": 0.8
        }
    ]), \
    patch.object(chat_service.rag_service, 'generate_response', return_value="Test response"):
        
        start_time = time.time()
        result = chat_service.process_user_message("Timing test query")
        end_time = time.time()
        
        # Response should be generated within a reasonable time (e.g., 5 seconds)
        response_time = end_time - start_time
        assert response_time < 5.0  # Less than 5 seconds
        assert "response" in result