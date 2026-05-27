from pydantic import BaseModel, EmailStr
from typing import Optional
import uuid


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int  # segundos


class RefreshRequest(BaseModel):
    refresh_token: str


class UserResponse(BaseModel):
    id: uuid.UUID
    name: str
    email: str
    role: str
    agency_id: uuid.UUID
    avatar_url: Optional[str] = None
    status: str

    model_config = {"from_attributes": True}


class AuthResponse(BaseModel):
    tokens: TokenResponse
    user: UserResponse
