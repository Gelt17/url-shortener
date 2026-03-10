from pydantic import BaseModel, HttpUrl, ConfigDict
from datetime import datetime

class LinkBase(BaseModel):
    original_url: HttpUrl

class LinkCreate(LinkBase):
    pass

class LinkOut(LinkBase):
    short_id: str
    short_url: str
    created_at: datetime
    clicks: int

    model_config = ConfigDict(from_attributes=True)

class LinkStats(BaseModel):
    short_id: str
    original_url: str
    clicks: int
