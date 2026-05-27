"""Workflows router — CRUD de workflows e steps."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import uuid

from app.core.database import get_db
from app.core.exceptions import NotFoundError
from app.auth.dependencies import get_current_user
from app.agencies.models import User
from app.workflows.models import Workflow, WorkflowStep

router = APIRouter(prefix="/workflows", tags=["workflows"])

# ── Schemas ──────────────────────────────────────────────────

class WorkflowStepCreate(BaseModel):
    name: str
    order_index: int
    responsible_role: Optional[str] = None
    requires_client_approval: bool = False
    color: str = "#7C3AED"

class WorkflowCreate(BaseModel):
    name: str
    description: Optional[str] = None
    is_template: bool = False
    steps: List[WorkflowStepCreate] = []

class WorkflowStepResponse(BaseModel):
    id: uuid.UUID
    name: str
    order_index: int
    responsible_role: Optional[str]
    requires_client_approval: bool
    color: str
    model_config = {"from_attributes": True}

class WorkflowResponse(BaseModel):
    id: uuid.UUID
    name: str
    description: Optional[str]
    is_template: bool
    created_at: datetime
    # Aqui em um app real você carregaria as steps na resposta. 
    # Por simplicidade omitiremos ou usaremos lazy loading.
    model_config = {"from_attributes": True}

# ── Endpoints ────────────────────────────────────────────────

@router.get("", response_model=List[WorkflowResponse])
async def list_workflows(
    is_template: Optional[bool] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    q = select(Workflow).where(Workflow.agency_id == current_user.agency_id)
    if is_template is not None:
        q = q.where(Workflow.is_template == is_template)
    result = await db.execute(q.order_by(Workflow.name))
    return result.scalars().all()


@router.post("", response_model=WorkflowResponse, status_code=201)
async def create_workflow(
    data: WorkflowCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    wf = Workflow(
        agency_id=current_user.agency_id,
        name=data.name,
        description=data.description,
        is_template=data.is_template,
    )
    db.add(wf)
    await db.flush()  # Para obter o wf.id

    for step_data in data.steps:
        step = WorkflowStep(
            workflow_id=wf.id,
            **step_data.model_dump(),
        )
        db.add(step)
    
    await db.commit()
    await db.refresh(wf)
    return wf


@router.get("/{workflow_id}", response_model=WorkflowResponse)
async def get_workflow(
    workflow_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Workflow).where(and_(Workflow.id == workflow_id, Workflow.agency_id == current_user.agency_id))
    )
    wf = result.scalar_one_or_none()
    if not wf:
        raise NotFoundError("Workflow")
    return wf

@router.delete("/{workflow_id}", status_code=204)
async def delete_workflow(
    workflow_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Workflow).where(and_(Workflow.id == workflow_id, Workflow.agency_id == current_user.agency_id))
    )
    wf = result.scalar_one_or_none()
    if not wf:
        raise NotFoundError("Workflow")
    await db.delete(wf)
    await db.commit()
