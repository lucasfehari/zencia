"""Clientes router — CRUD completo."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime
from enum import Enum
import uuid

from app.core.database import get_db
from app.core.exceptions import NotFoundError
from app.auth.dependencies import get_current_user
from app.agencies.models import User
from app.clients.models import Client, ClientStatus

router = APIRouter(prefix="/clients", tags=["clients"])

# ── Schemas inline ───────────────────────────────────────────

class ClientCreate(BaseModel):
    name: str
    contact_person: Optional[str] = None
    contact_email: Optional[EmailStr] = None
    phone: Optional[str] = None
    notes: Optional[str] = None
    status: str = "active"

class ClientUpdate(BaseModel):
    name: Optional[str] = None
    contact_person: Optional[str] = None
    contact_email: Optional[EmailStr] = None
    phone: Optional[str] = None
    notes: Optional[str] = None
    status: Optional[str] = None

class ClientResponse(BaseModel):
    id: uuid.UUID
    name: str
    contact_person: Optional[str]
    contact_email: Optional[str]
    phone: Optional[str]
    status: str
    notes: Optional[str]
    created_at: datetime
    model_config = {"from_attributes": True}

# ── Endpoints ────────────────────────────────────────────────

@router.get("", response_model=List[ClientResponse])
async def list_clients(
    status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    q = select(Client).where(Client.agency_id == current_user.agency_id)
    if status:
        q = q.where(Client.status == status)
    if search:
        q = q.where(Client.name.ilike(f"%{search}%"))
    result = await db.execute(q.order_by(Client.name))
    return result.scalars().all()


@router.post("", response_model=ClientResponse, status_code=201)
async def create_client(
    data: ClientCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    client = Client(
        agency_id=current_user.agency_id,
        name=data.name,
        contact_person=data.contact_person,
        contact_email=data.contact_email,
        phone=data.phone,
        notes=data.notes,
        status=ClientStatus(data.status),
    )
    db.add(client)
    await db.commit()
    await db.refresh(client)
    return client


@router.get("/{client_id}", response_model=ClientResponse)
async def get_client(
    client_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Client).where(and_(Client.id == client_id, Client.agency_id == current_user.agency_id))
    )
    client = result.scalar_one_or_none()
    if not client:
        raise NotFoundError("Cliente")
    return client


@router.patch("/{client_id}", response_model=ClientResponse)
async def update_client(
    client_id: uuid.UUID,
    data: ClientUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Client).where(and_(Client.id == client_id, Client.agency_id == current_user.agency_id))
    )
    client = result.scalar_one_or_none()
    if not client:
        raise NotFoundError("Cliente")
    for field, value in data.model_dump(exclude_none=True).items():
        if field == "status":
            value = ClientStatus(value)
        setattr(client, field, value)
    await db.commit()
    await db.refresh(client)
    return client


@router.delete("/{client_id}", status_code=204)
async def delete_client(
    client_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Client).where(and_(Client.id == client_id, Client.agency_id == current_user.agency_id))
    )
    client = result.scalar_one_or_none()
    if not client:
        raise NotFoundError("Cliente")
    await db.delete(client)
    await db.commit()
