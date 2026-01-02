from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db

router = APIRouter()

@router.get("/content/modules", response_model=List[schemas.CourseModuleResponse])
def get_course_modules(
    db: Session = Depends(get_db)
):
    """
    Get all course modules.
    """
    modules = crud.get_all_course_modules(db)
    return modules

@router.get("/content/modules/{module_id}/chapters", response_model=List[schemas.ChapterResponse])
def get_chapters_for_module(
    module_id: int,
    db: Session = Depends(get_db)
):
    """
    Get all chapters for a specific module.
    """
    chapters = crud.get_chapters_by_module(db, module_id)
    if not chapters:
        raise HTTPException(status_code=404, detail="Module not found or has no chapters")
    return chapters

@router.get("/content/chapters/{chapter_id}", response_model=schemas.ChapterResponse)
def get_chapter(
    chapter_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific chapter content.
    """
    chapter = crud.get_chapter(db, chapter_id)
    if not chapter:
        raise HTTPException(status_code=404, detail="Chapter not found")
    return chapter