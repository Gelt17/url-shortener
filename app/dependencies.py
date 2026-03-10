from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.config import get_settings
from functools import lru_cache

@lru_cache()
def get_engine():
    settings = get_settings()
    return create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
    )

@lru_cache()
def get_session_local():
    engine = get_engine()
    return sessionmaker(autoflush=False, bind=engine)

def get_db() -> Session:
    """Зависимость для получения сессии БД."""

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()