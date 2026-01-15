from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID
from pydantic import ValidationError
from ..models.textbook_content import TextbookContent
from ..services.textbook_service import TextbookContentService
from ..src.vector_db import VectorDB
from ..src.logging_config import get_logger, log_safety_event

router = APIRouter()
logger = get_logger(__name__)

# This would be injected in a real application
# For now, we'll create a simple instance
vector_db = VectorDB(
    host="http://localhost:6333",  # Placeholder - would come from config
    api_key="",
    collection_name="textbook_content"
)
textbook_service = TextbookContentService(vector_db)

@router.get("/", response_model=List[TextbookContent])
async def get_textbook_contents(
    part: Optional[str] = Query(None, description="Filter by textbook part"),
    week: Optional[int] = Query(None, ge=1, le=13, description="Filter by week (1-13)")
):
    """
    Retrieve all textbook content organized by parts and weeks
    """
    try:
        # Input validation
        if week is not None and (week < 1 or week > 13):
            logger.warning(f"Invalid week parameter: {week}")
            raise HTTPException(status_code=400, detail="Week must be between 1 and 13")

        logger.info(f"Retrieving textbook contents - part: {part}, week: {week}")
        contents = await textbook_service.get_all_contents(part=part, week=week)
        logger.info(f"Found {len(contents)} textbook contents")
        return contents
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except ValidationError as ve:
        logger.error(f"Validation error retrieving textbook contents: {ve}")
        log_safety_event("validation_error", {"endpoint": "/textbook/contents", "error": str(ve)})
        raise HTTPException(status_code=422, detail="Validation error")
    except Exception as e:
        logger.error(f"Unexpected error retrieving textbook contents: {e}")
        log_safety_event("unexpected_error", {"endpoint": "/textbook/contents", "error": str(e)})
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/{content_id}", response_model=TextbookContent)
async def get_textbook_content_by_id(content_id: UUID):
    """
    Retrieve a specific textbook content section by ID
    """
    try:
        logger.info(f"Retrieving textbook content with ID: {content_id}")
        content = await textbook_service.get_content_by_id(content_id)
        if not content:
            logger.warning(f"Textbook content with ID {content_id} not found")
            raise HTTPException(status_code=404, detail="Content not found")
        logger.info(f"Retrieved textbook content: {content.title}")
        return content
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except ValidationError as ve:
        logger.error(f"Validation error retrieving textbook content by ID: {ve}")
        log_safety_event("validation_error", {"endpoint": f"/textbook/contents/{content_id}", "error": str(ve)})
        raise HTTPException(status_code=422, detail="Validation error")
    except Exception as e:
        logger.error(f"Unexpected error retrieving textbook content with ID {content_id}: {e}")
        log_safety_event("unexpected_error", {"endpoint": f"/textbook/contents/{content_id}", "error": str(e)})
        raise HTTPException(status_code=500, detail="Internal server error")