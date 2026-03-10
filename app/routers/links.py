from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse

from app import crud, schemas, dependencies
from app.config import get_settings

router = APIRouter()
settings = get_settings()

@router.post("/shorten", response_model=schemas.LinkOut, status_code=status.HTTP_201_CREATED)
def shorten_link(link: schemas.LinkCreate, db: Session = Depends(dependencies.get_db)):
    """Создаёт короткую ссылку."""

    db_link = crud.create_link(db, link)
    short_url = f"{settings.BASE_URL}/{db_link.short_id}"

    return schemas.LinkOut(
        original_url=db_link.original_url,
        short_id=db_link.short_id,
        short_url=short_url,
        created_at=db_link.created_at,
        clicks=db_link.clicks
    )

@router.get("/{short_id}")
def redirect_to_original(short_id: str, db: Session = Depends(dependencies.get_db)):
    """Редирект на оригинальный URL."""
    link = crud.get_link_by_short_id(db, short_id)
    if not link:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")
    crud.increment_clicks(db, link)
    return RedirectResponse(url=link.original_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT)

@router.get("/stats/{short_id}", response_model=schemas.LinkStats)
def get_stats(short_id: str, db: Session = Depends(dependencies.get_db)):
    """Возвращает статистику переходов."""
    link = crud.get_link_stats(db, short_id)
    return schemas.LinkStats(
        short_id=link.short_id,
        original_url=link.original_url,
        clicks=link.clicks
    )
