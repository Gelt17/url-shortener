from sqlalchemy.orm import Session
from app import models, schemas, utils
from fastapi import HTTPException, status

def create_link(db: Session, link: schemas.LinkCreate) -> models.Link:
    """Создаёт новую запись о ссылке."""
    for _ in range(10):
        short_id = utils.generate_short_id()
        if not db.query(models.Link).filter(models.Link.short_id == short_id).first():
            break
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not generate unique short ID"
        )
    db_links = models.Link(
        original_url=str(link.original_url),
        short_id=short_id
    )
    db.add(db_links)
    db.commit()
    db.refresh(db_links)
    return db_links

def get_link_by_short_id(db: Session, short_id:str) -> models.Link | None:
    """Возвращает ссылку по short_id или None."""

    return db.query(models.Link).filter(models.Link.short_id == short_id).first()

def increment_clicks(db: Session, link: models.Link) -> models.Link:
    """Увеличивает счётчик переходов и сохраняет."""
    link.clicks += 1
    db.commit()
    db.refresh(link)
    return link

def get_link_stats(db: Session, short_id: str) -> models.Link:
    """Возвращает ссылку для статистики или 404."""

    link = get_link_by_short_id(db, short_id)
    if not link:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")
    return link