from typing import List, Optional
from ..models.base_entities import TextbookContent
from ..models.textbook_content import TextbookContentCreate, TextbookContentUpdate
from ..src.vector_db import VectorDB
from ..src.logging_config import get_logger, log_safety_event
from uuid import UUID, uuid4
from datetime import datetime

logger = get_logger(__name__)

class TextbookContentService:
    def __init__(self, vector_db: VectorDB):
        self.vector_db = vector_db
        self.contents: List[TextbookContent] = []

    async def create_content(self, content_data: TextbookContentCreate) -> TextbookContent:
        """Create a new textbook content entry"""
        try:
            content = TextbookContent(
                id=uuid4(),
                title=content_data.title,
                content=content_data.content,
                part=content_data.part,
                week=content_data.week,
                prerequisites=content_data.prerequisites,
                learning_objectives=content_data.learning_objectives,
                embedded_code=content_data.embedded_code,
                diagrams=content_data.diagrams,
                created_at=datetime.now(),
                updated_at=datetime.now(),
                version=content_data.version
            )

            self.contents.append(content)

            # Add content to vector database for RAG functionality
            self.vector_db.add_texts(
                texts=[content.content],
                metadatas=[{
                    "id": str(content.id),
                    "title": content.title,
                    "part": content.part,
                    "week": content.week
                }],
                ids=[str(content.id)]
            )

            logger.info(f"Created new textbook content: {content.title} (ID: {content.id})")
            log_safety_event("content_created", {
                "content_id": str(content.id),
                "title": content.title,
                "part": content.part,
                "week": content.week
            })
            return content
        except Exception as e:
            logger.error(f"Error creating textbook content: {e}")
            log_safety_event("content_creation_error", {
                "error": str(e),
                "content_title": content_data.title
            }, "ERROR")
            raise

    async def get_content_by_id(self, content_id: UUID) -> Optional[TextbookContent]:
        """Get a textbook content by its ID"""
        try:
            for content in self.contents:
                if content.id == content_id:
                    logger.info(f"Retrieved textbook content: {content.title} (ID: {content.id})")
                    log_safety_event("content_accessed", {
                        "content_id": str(content.id),
                        "title": content.title
                    })
                    return content
            logger.warning(f"Textbook content with ID {content_id} not found")
            log_safety_event("content_not_found", {
                "content_id": str(content_id)
            }, "WARNING")
            return None
        except Exception as e:
            logger.error(f"Error retrieving textbook content by ID {content_id}: {e}")
            log_safety_event("content_retrieval_error", {
                "content_id": str(content_id),
                "error": str(e)
            }, "ERROR")
            raise

    async def get_all_contents(self, part: Optional[str] = None, week: Optional[int] = None) -> List[TextbookContent]:
        """Get all textbook contents, optionally filtered by part or week"""
        try:
            filtered_contents = self.contents

            if part:
                filtered_contents = [c for c in filtered_contents if c.part == part]

            if week is not None:
                filtered_contents = [c for c in filtered_contents if c.week == week]

            logger.info(f"Retrieved {len(filtered_contents)} textbook contents (part={part}, week={week})")
            log_safety_event("contents_accessed", {
                "count": len(filtered_contents),
                "part": part,
                "week": week
            })
            return filtered_contents
        except Exception as e:
            logger.error(f"Error retrieving textbook contents: {e}")
            log_safety_event("contents_retrieval_error", {
                "error": str(e),
                "part": part,
                "week": week
            }, "ERROR")
            raise

    async def update_content(self, content_id: UUID, content_data: TextbookContentUpdate) -> Optional[TextbookContent]:
        """Update a textbook content entry"""
        try:
            for i, content in enumerate(self.contents):
                if content.id == content_id:
                    # Store old values for logging
                    old_title = content.title

                    # Update fields that are provided in the update
                    if content_data.title is not None:
                        content.title = content_data.title
                    if content_data.content is not None:
                        content.content = content_data.content
                    if content_data.part is not None:
                        content.part = content_data.part
                    if content_data.week is not None:
                        content.week = content_data.week
                    if content_data.prerequisites is not None:
                        content.prerequisites = content_data.prerequisites
                    if content_data.learning_objectives is not None:
                        content.learning_objectives = content_data.learning_objectives
                    if content_data.embedded_code is not None:
                        content.embedded_code = content_data.embedded_code
                    if content_data.diagrams is not None:
                        content.diagrams = content_data.diagrams
                    if content_data.version is not None:
                        content.version = content_data.version

                    content.updated_at = datetime.now()

                    # Update content in vector database
                    self.vector_db.add_texts(
                        texts=[content.content],
                        metadatas=[{
                            "id": str(content.id),
                            "title": content.title,
                            "part": content.part,
                            "week": content.week
                        }],
                        ids=[str(content.id)]
                    )

                    self.contents[i] = content
                    logger.info(f"Updated textbook content: {old_title} -> {content.title} (ID: {content.id})")
                    log_safety_event("content_updated", {
                        "content_id": str(content.id),
                        "old_title": old_title,
                        "new_title": content.title
                    })
                    return content

            logger.warning(f"Attempted to update non-existent content with ID: {content_id}")
            log_safety_event("content_update_not_found", {
                "content_id": str(content_id)
            }, "WARNING")
            return None
        except Exception as e:
            logger.error(f"Error updating textbook content with ID {content_id}: {e}")
            log_safety_event("content_update_error", {
                "content_id": str(content_id),
                "error": str(e)
            }, "ERROR")
            raise

    async def delete_content(self, content_id: UUID) -> bool:
        """Delete a textbook content entry"""
        try:
            for i, content in enumerate(self.contents):
                if content.id == content_id:
                    logger.info(f"Deleting textbook content: {content.title} (ID: {content.id})")
                    log_safety_event("content_deletion", {
                        "content_id": str(content.id),
                        "title": content.title
                    })
                    del self.contents[i]
                    return True
            logger.warning(f"Attempted to delete non-existent content with ID: {content_id}")
            log_safety_event("content_deletion_not_found", {
                "content_id": str(content_id)
            }, "WARNING")
            return False
        except Exception as e:
            logger.error(f"Error deleting textbook content with ID {content_id}: {e}")
            log_safety_event("content_deletion_error", {
                "content_id": str(content_id),
                "error": str(e)
            }, "ERROR")
            raise