from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers import links
from app.dependencies import get_engine
from app.models import Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=get_engine())
    yield

app = FastAPI(title="URL Shortener", version="1.0.0", lifespan=lifespan)

app.include_router(links.router)

@app.get("/")
def root():
    return {"message": "URL Shortener API. Go to /docs for documentation."}