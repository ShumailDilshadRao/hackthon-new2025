import pytest
from unittest.mock import Mock, AsyncMock
from uuid import uuid4
from datetime import datetime

from backend.src.models.base_entities import TextbookContent
from backend.src.services.textbook_service import TextbookContentService
from backend.src.models.textbook_content import TextbookContentCreate


@pytest.fixture
def mock_vector_db():
    """Mock vector database for testing"""
    return Mock()


@pytest.fixture
def textbook_service(mock_vector_db):
    """Create a textbook service instance for testing"""
    return TextbookContentService(mock_vector_db)


@pytest.mark.asyncio
async def test_create_content(textbook_service, mock_vector_db):
    """Test creating a new textbook content"""
    # Arrange
    content_data = TextbookContentCreate(
        title="Test Content",
        content="This is test content",
        part="Part I: Physical AI Foundations",
        week=1,
        prerequisites=["Basic Python"],
        learning_objectives=["Understand basic concepts"],
        embedded_code=[],
        diagrams=[],
        version="1.0.0"
    )
    
    # Act
    result = await textbook_service.create_content(content_data)
    
    # Assert
    assert result.title == "Test Content"
    assert result.content == "This is test content"
    assert result.part == "Part I: Physical AI Foundations"
    assert result.week == 1
    assert "Basic Python" in result.prerequisites
    assert "Understand basic concepts" in result.learning_objectives
    assert result.version == "1.0.0"
    
    # Verify vector DB was called
    assert mock_vector_db.add_texts.called


@pytest.mark.asyncio
async def test_get_content_by_id_found(textbook_service):
    """Test retrieving a textbook content by ID"""
    # Arrange
    content_data = TextbookContentCreate(
        title="Test Content",
        content="This is test content",
        part="Part I: Physical AI Foundations",
        week=1,
        prerequisites=[],
        learning_objectives=[],
        embedded_code=[],
        diagrams=[],
        version="1.0.0"
    )
    
    created_content = await textbook_service.create_content(content_data)
    content_id = created_content.id
    
    # Act
    result = await textbook_service.get_content_by_id(content_id)
    
    # Assert
    assert result is not None
    assert result.id == content_id
    assert result.title == "Test Content"


@pytest.mark.asyncio
async def test_get_content_by_id_not_found(textbook_service):
    """Test retrieving a non-existent textbook content by ID"""
    # Arrange
    non_existent_id = uuid4()
    
    # Act
    result = await textbook_service.get_content_by_id(non_existent_id)
    
    # Assert
    assert result is None


@pytest.mark.asyncio
async def test_get_all_contents_filtered():
    """Test retrieving all textbook contents with filters"""
    # Arrange
    mock_vector_db = Mock()
    service = TextbookContentService(mock_vector_db)
    
    # Create test content
    content1 = TextbookContentCreate(
        title="Content 1",
        content="Content 1",
        part="Part I: Physical AI Foundations",
        week=1,
        prerequisites=[],
        learning_objectives=[],
        embedded_code=[],
        diagrams=[],
        version="1.0.0"
    )
    
    content2 = TextbookContentCreate(
        title="Content 2",
        content="Content 2",
        part="Part II: ROS 2 Simulation",
        week=2,
        prerequisites=[],
        learning_objectives=[],
        embedded_code=[],
        diagrams=[],
        version="1.0.0"
    )
    
    await service.create_content(content1)
    await service.create_content(content2)
    
    # Act
    filtered_contents = await service.get_all_contents(part="Part I: Physical AI Foundations")
    
    # Assert
    assert len(filtered_contents) == 1
    assert filtered_contents[0].title == "Content 1"


def test_textbook_content_model():
    """Test the TextbookContent Pydantic model"""
    # Arrange
    content_id = uuid4()
    
    # Act
    content = TextbookContent(
        id=content_id,
        title="Test Content",
        content="This is test content",
        part="Part I: Physical AI Foundations",
        week=1,
        prerequisites=["Basic Python"],
        learning_objectives=["Understand basic concepts"],
        embedded_code=[],
        diagrams=[],
        created_at=datetime.now(),
        updated_at=datetime.now(),
        version="1.0.0"
    )
    
    # Assert
    assert content.id == content_id
    assert content.title == "Test Content"
    assert content.content == "This is test content"
    assert content.part == "Part I: Physical AI Foundations"
    assert content.week == 1
    assert "Basic Python" in content.prerequisites
    assert "Understand basic concepts" in content.learning_objectives
    assert content.version == "1.0.0"