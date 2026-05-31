import datetime as dt

from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    master_id: int
    rating: int = Field(ge=1, le=5)
    text: str | None = None


class ReviewResponse(BaseModel):
    id: int
    client_id: int
    client_name: str | None = None
    master_id: int
    master_name: str | None = None
    rating: int
    text: str | None
    created_at: dt.datetime | None = None

    model_config = {"from_attributes": True}
