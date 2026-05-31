from pydantic import BaseModel


class ServiceCreate(BaseModel):
    name: str
    description: str | None = None
    price: float
    duration_minutes: int
    category_id: int
    image_url: str | None = None
    is_active: bool = True


class ServiceUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    duration_minutes: int | None = None
    category_id: int | None = None
    image_url: str | None = None
    is_active: bool | None = None


class ServiceResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    duration_minutes: int
    category_id: int
    category_name: str | None = None
    image_url: str | None = None
    is_active: bool

    model_config = {"from_attributes": True}
