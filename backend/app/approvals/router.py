"""Approvals router — Controle do Portal do Cliente."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime
import uuid

from app.core.database import get_db
from app.core.exceptions import NotFoundError, ValidationError
from app.auth.dependencies import get_current_user
from app.agencies.models import User
from app.approvals.models import Approval, ApprovalStatus

router = APIRouter(prefix="/approvals", tags=["approvals"])

# ── Schemas ──────────────────────────────────────────────────

class ApprovalCreate(BaseModel):
    client_id: uuid.UUID
    task_id: uuid.UUID
    title: str
    description: Optional[str] = None
    version: int = 1

class ApprovalAction(BaseModel):
    action: str  # "approve" ou "reject"
    feedback: Optional[str] = None

class ApprovalResponse(BaseModel):
    id: uuid.UUID
    client_id: uuid.UUID
    task_id: uuid.UUID
    title: str
    description: Optional[str]
    version: int
    status: str
    token: Optional[str]
    created_at: datetime
    model_config = {"from_attributes": True}

# ── Endpoints ────────────────────────────────────────────────

@router.get("", response_model=List[ApprovalResponse])
async def list_approvals(
    client_id: Optional[uuid.UUID] = Query(None),
    status: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    from app.clients.models import Client
    # Garante que só pega aprovações da agência do usuário logado
    q = (
        select(Approval)
        .join(Client, Client.id == Approval.client_id)
        .where(Client.agency_id == current_user.agency_id)
    )
    if client_id:
        q = q.where(Approval.client_id == client_id)
    if status:
        q = q.where(Approval.status == status)
    result = await db.execute(q.order_by(Approval.created_at.desc()))
    return result.scalars().all()


@router.post("", response_model=ApprovalResponse, status_code=201)
async def create_approval(
    data: ApprovalCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # Gerar um token único simples
    import secrets
    token = secrets.token_urlsafe(32)
    
    appr = Approval(
        client_id=data.client_id,
        task_id=data.task_id,
        title=data.title,
        description=data.description,
        version=data.version,
        status=ApprovalStatus.PENDING,
        token=token,
    )
    db.add(appr)
    await db.commit()
    await db.refresh(appr)
    return appr


@router.post("/{approval_id}/action")
async def client_action(
    approval_id: uuid.UUID,
    data: ApprovalAction,
    # Em produção isso estaria protegido pelo token do cliente e não get_current_user.
    # Mas como simplificação para a API restrita de agência também permitiremos agir.
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    from app.clients.models import Client
    result = await db.execute(
        select(Approval)
        .join(Client, Client.id == Approval.client_id)
        .where(and_(Approval.id == approval_id, Client.agency_id == current_user.agency_id))
    )
    appr = result.scalar_one_or_none()
    if not appr:
        raise NotFoundError("Approval")
        
    if appr.status != ApprovalStatus.PENDING:
        raise ValidationError("Aprovação já foi processada.")

    if data.action == "approve":
        appr.status = ApprovalStatus.APPROVED
    elif data.action == "reject":
        if not data.feedback:
            raise ValidationError("Feedback é obrigatório para rejeição.")
        appr.status = ApprovalStatus.REJECTED
    else:
        raise ValidationError("Ação inválida")
        
    from datetime import timezone
    appr.resolved_at = datetime.now(timezone.utc).isoformat()
    # Adicionaria o log de feedback aqui em models apropriados
    
    await db.commit()
    return {"status": appr.status}
