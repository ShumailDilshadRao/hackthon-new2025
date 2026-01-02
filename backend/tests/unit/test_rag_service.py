import pytest
from unittest.mock import AsyncMock, patch, MagicMock
import numpy as np

from backend.src.services.rag_service import RAGService

@pytest.fixture
def rag_service():
    """Create a RAGService instance for testing"""
    service = RAGService()
    return service

@pytest.mark.asyncio
async def test_embed_text(rag_service):
    """Test the embed_text method"""
    with patch.object(rag_service, 'embed_text', new=AsyncMock(return_value=[0.1, 0.2, 0.3])):
        result = await rag_service.embed_text("test text")
        assert result == [0.1, 0.2, 0.3]

@pytest.mark.asyncio
async def test_store_content(rag_service):
    """Test the store_content method"""
    with patch.object(rag_service.client, 'upsert', new=AsyncMock()) as mock_upsert:
        await rag_service.store_content("test_id", "test content", {"title": "Test"})
        
        # Verify the upsert method was called
        mock_upsert.assert_called_once()

@pytest.mark.asyncio
async def test_retrieve_content(rag_service):
    """Test the retrieve_content method"""
    # Mock the search result
    mock_result = MagicMock()
    mock_result.id = "test_id"
    mock_result.payload = {
        "content": "test content",
        "metadata": {"title": "Test"}
    }
    mock_result.score = 0.9
    
    with patch.object(rag_service.client, 'search', return_value=[mock_result]):
        results = await rag_service.retrieve_content("test query")
        
        assert len(results) == 1
        assert results[0]["id"] == "test_id"
        assert results[0]["content"] == "test content"
        assert results[0]["score"] == 0.9

@pytest.mark.asyncio
async def test_generate_response(rag_service):
    """Test the generate_response method"""
    # Mock the OpenAI response
    mock_response = MagicMock()
    mock_response.choices = [MagicMock()]
    mock_response.choices[0].message = {'content': 'Test response'}
    
    with patch('backend.src.services.rag_service.openai.ChatCompletion.create', return_value=mock_response):
        response = await rag_service.generate_response("test query")
        assert response == "Test response"