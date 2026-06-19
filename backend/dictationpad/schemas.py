from typing import Literal, Optional
from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    username: str
    password: str
    role: Literal["ADMINISTRATOR", "USER"] = "USER"


class UserUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[Literal["ADMINISTRATOR", "USER"]] = None


class UserOut(BaseModel):
    id: int
    username: str
    role: str

    model_config = {"from_attributes": True}
