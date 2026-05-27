from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
import uuid


class AgencyCreate(BaseModel):
    name: str
    cnpj: Optional[str] = None
    contact_email: EmailStr
    phone: Optional[str] = None


class AgencyUpdate(BaseModel):
    name: Optional[str] = None
    cnpj: Optional[str] = None
    contact_email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class AgencyResponse(BaseModel):
    id: uuid.UUID
    name: str
    cnpj: Optional[str]
    contact_email: str
    phone: Optional[str]
    plan: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str = "agency_member"


class UserUpdate(BaseModel):
    name: Optional[str] = None
    avatar_url: Optional[str] = None
    cost_per_hour: Optional[str] = None


class UserResponse(BaseModel):
    id: uuid.UUID
    name: str
    email: str
    role: str
    status: str
    avatar_url: Optional[str]
    cost_per_hour: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


class InviteCreate(BaseModel):
    email: EmailStr
    role: str = "agency_member"


class RegisterRequest(BaseModel):
    agency_name: str
    user_name: str
    email: EmailStr
    password: str
