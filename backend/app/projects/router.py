"""Projetos router — CRUD + listagem de tasks."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime, date
from decimal import Decimal
import uuid

from app.core.database import get_db
from app.core.exceptions import NotFoundError
from app.auth.dependencies import get_current_user
from app.agencies.models import User
from app.projects.models import Project, ProjectStatus

router = APIRouter(prefix="/projects", tags=["projects"])

# ── Schemas ──────────────────────────────────────────────────

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    client_id: Optional[uuid.UUID] = None
    workflow_id: Optional[uuid.UUID] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    contract_value: Optional[Decimal] = None

class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    contract_value: Optional[Decimal] = None

class ProjectResponse(BaseModel):
    id: uuid.UUID
    name: str
    description: Optional[str]
    client_id: Optional[uuid.UUID]
    workflow_id: Optional[uuid.UUID]
    status: str
    start_date: Optional[date]
    end_date: Optional[date]
    contract_value: Optional[Decimal]
    created_at: datetime
    model_config = {"from_attributes": True}

# ── Endpoints ────────────────────────────────────────────────

@router.get("", response_model=List[ProjectResponse])
async def list_projects(
    client_id: Optional[uuid.UUID] = Query(None),
    status: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    q = select(Project).where(Project.agency_id == current_user.agency_id)
    if client_id:
        q = q.where(Project.client_id == client_id)
    if status:
        q = q.where(Project.status == status)
    result = await db.execute(q.order_by(Project.created_at.desc()))
    return result.scalars().all()


@router.post("", response_model=ProjectResponse, status_code=201)
async def create_project(
    data: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    project = Project(
        agency_id=current_user.agency_id,
        created_by_user_id=current_user.id,
        **data.model_dump(),
    )
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return project


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    project_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Project).where(and_(Project.id == project_id, Project.agency_id == current_user.agency_id))
    )
    project = result.scalar_one_or_none()
    if not project:
        raise NotFoundError("Projeto")
    return project


@router.patch("/{project_id}", response_model=ProjectResponse)
async def update_project(
    project_id: uuid.UUID,
    data: ProjectUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Project).where(and_(Project.id == project_id, Project.agency_id == current_user.agency_id))
    )
    project = result.scalar_one_or_none()
    if not project:
        raise NotFoundError("Projeto")
    for field, value in data.model_dump(exclude_none=True).items():
        if field == "status":
            value = ProjectStatus(value)
        setattr(project, field, value)
    await db.commit()
    await db.refresh(project)
    return project


@router.delete("/{project_id}", status_code=204)
async def delete_project(
    project_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Project).where(and_(Project.id == project_id, Project.agency_id == current_user.agency_id))
    )
    project = result.scalar_one_or_none()
    if not project:
        raise NotFoundError("Projeto")
    await db.delete(project)
    await db.commit()
