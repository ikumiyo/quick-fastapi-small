from pydantic import BaseModel, EmailStr


class HealthResponse(BaseModel):
    message: str


class UserBase(BaseModel):
    email: EmailStr
    full_name: str


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int
    is_active: bool

    model_config = {"from_attributes": True}
