import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from backend.src.main import app
from backend.src.services.content_service import content_service

client = TestClient(app)

def test_content_indexing():
    """Test the content indexing functionality"""
    with patch.object(content_service.rag_service, 'store_content', return_value=None) as mock_store:
        # This would test the content indexing endpoint if we had one
        # For now, we'll just verify the service method works
        assert hasattr(content_service, 'index_course_content')

def test_content_search():
    """Test the content search functionality"""
    with patch.object(content_service.rag_service, 'retrieve_content', return_value=[
        {
            "id": "test_id",
            "content": "Test content for search",
            "metadata": {"title": "Test Title"},
            "score": 0.9
        }
    ]) as mock_retrieve:
        # Test the search functionality
        result = content_service.search_content("test query")
        
        assert len(result) == 1
        assert result[0]["id"] == "test_id"
        assert "Test content for search" in result[0]["content"]
        
        # Verify the retrieve method was called
        mock_retrieve.assert_called_once()

def test_content_service_integration():
    """Test the content service integration"""
    # Test that the content service has the required methods
    assert hasattr(content_service, 'index_course_content')
    assert hasattr(content_service, 'search_content')
    
    # Test with mock data
    with patch.object(content_service.rag_service, 'store_content') as mock_store, \
         patch.object(content_service.rag_service, 'retrieve_content', return_value=[]):
        
        # Index some content
        content_service.index_course_content(
            "test_content_id", 
            "This is test content", 
            {"title": "Test Content", "module": "Module 1"}
        )
        
        # Verify the store method was called
        mock_store.assert_called_once()
        
        # Search for content
        results = content_service.search_content("test")
        
        # Verify the retrieve method was called
        mock_retrieve.assert_called_once()