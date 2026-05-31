from pydantic import BaseModel, EmailStr


class MasterCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: str | None = None
    password: str
    specialization: str
    experience_years: int = 0
    bio: str | None = None
    photo_url: str | None = None


class MasterUpdate(BaseModel):
    specialization: str | None = None
    experience_years: int | None = None
    bio: str | None = None
    photo_url: str | None = None


class MasterResponse(BaseModel):
    id: int
    user_id: int
    full_name: str
    email: str
    phone: str | None
    specialization: str
    experience_years: int
    bio: str | None
    photo_url: str | None = None

    model_config = {"from_attributes": True}
