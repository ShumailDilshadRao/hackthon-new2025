from sqlalchemy.orm import Session
from .models import user as user_models
from .models import course_content as content_models
from .models import chat_session as chat_models
from . import schemas
from passlib.context import CryptContext
from typing import Optional

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def authenticate_user(db: Session, email: str, password: str) -> Optional[user_models.User]:
    user = get_user_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

# User CRUD operations
def get_user(db: Session, user_id: int):
    return db.query(user_models.User).filter(user_models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(user_models.User).filter(user_models.User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(user_models.User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = user_models.User(
        email=user.email,
        name=user.name,
        role=user.role,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Course content CRUD operations
def get_all_course_modules(db: Session):
    return db.query(content_models.CourseModule).all()

def get_course_module(db: Session, module_id: int):
    return db.query(content_models.CourseModule).filter(content_models.CourseModule.id == module_id).first()

def create_course_module(db: Session, module: schemas.CourseModuleCreate):
    db_module = content_models.CourseModule(**module.dict())
    db.add(db_module)
    db.commit()
    db.refresh(db_module)
    return db_module

def get_chapters_by_module(db: Session, module_id: int):
    return db.query(content_models.Chapter).filter(content_models.Chapter.module_id == module_id).all()

def get_chapter(db: Session, chapter_id: int):
    return db.query(content_models.Chapter).filter(content_models.Chapter.id == chapter_id).first()

def create_chapter(db: Session, chapter: schemas.ChapterCreate):
    db_chapter = content_models.Chapter(**chapter.dict())
    db.add(db_chapter)
    db.commit()
    db.refresh(db_chapter)
    return db_chapter

# Chat session CRUD operations
def get_chat_session(db: Session, session_id: int):
    return db.query(chat_models.ChatSession).filter(chat_models.ChatSession.id == session_id).first()

def create_chat_session(db: Session, session: schemas.ChatSessionCreate):
    db_session = chat_models.ChatSession(**session.dict())
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session

def get_chat_message(db: Session, message_id: int):
    return db.query(chat_models.ChatMessage).filter(chat_models.ChatMessage.id == message_id).first()

def create_chat_message(db: Session, message: schemas.ChatMessageCreate):
    db_message = chat_models.ChatMessage(**message.dict())
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

# User progress CRUD operations
def get_user_progress(db: Session, user_id: int, chapter_id: int):
    return db.query(content_models.UserProgress).filter(
        content_models.UserProgress.user_id == user_id,
        content_models.UserProgress.chapter_id == chapter_id
    ).first()

def create_user_progress(db: Session, progress: schemas.UserProgressCreate):
    db_progress = content_models.UserProgress(**progress.dict())
    db.add(db_progress)
    db.commit()
    db.refresh(db_progress)
    return db_progress

def update_user_progress(db: Session, user_id: int, chapter_id: int, progress_update: schemas.UserProgressUpdate):
    db_progress = get_user_progress(db, user_id, chapter_id)
    if db_progress:
        for field, value in progress_update.dict(exclude_unset=True).items():
            setattr(db_progress, field, value)
        db.commit()
        db.refresh(db_progress)
    return db_progress