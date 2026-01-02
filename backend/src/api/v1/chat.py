from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db

router = APIRouter()

@router.post("/chat", response_model=schemas.ChatSessionResponse)
def create_chat_session(
    message: schemas.ChatMessageCreate,
    db: Session = Depends(get_db)
):
    """
    Start a new chat session with the AI tutor.
    """
    # Create a new chat session
    chat_session = schemas.ChatSessionCreate(
        user_id=message.session_id,  # This is actually user_id in the context
        title=message.content[:50] + "..." if len(message.content) > 50 else message.content
    )
    db_chat_session = crud.create_chat_session(db, chat_session)

    # Add the initial message
    message.session_id = db_chat_session.id
    db_message = crud.create_chat_message(db, message)

    return db_chat_session

@router.get("/chat/{session_id}", response_model=schemas.ChatSessionResponse)
def get_chat_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific chat session and its history.
    """
    chat_session = crud.get_chat_session(db, session_id)
    if not chat_session:
        raise HTTPException(status_code=404, detail="Chat session not found")
    return chat_session

@router.post("/chat/{session_id}/message", response_model=schemas.ChatMessageResponse)
def add_message_to_chat(
    session_id: int,
    message: schemas.ChatMessageCreate,
    db: Session = Depends(get_db)
):
    """
    Add a message to an existing chat session.
    """
    # Verify the session exists
    chat_session = crud.get_chat_session(db, session_id)
    if not chat_session:
        raise HTTPException(status_code=404, detail="Chat session not found")

    # Add the message to the session
    message.session_id = session_id
    db_message = crud.create_chat_message(db, message)

    return db_message