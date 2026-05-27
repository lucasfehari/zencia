from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import date
import uuid
from app.core.database import get_db
from app.auth.dependencies import get_current_user, require_role
from app.agencies.models import User
from .service import FinancialService
from .schemas import (
    ContractCreate,
    ContractResponse,
    InvoiceCreate,
    InvoiceResponse,
    InvoiceMarkPaid,
    ProfitabilityResponse,
)

router = APIRouter(prefix="/financial", tags=["financial"])


@router.post("/contracts", response_model=ContractResponse, status_code=201)
async def create_contract(
    data: ContractCreate,
    current_user: User = Depends(require_role(["agency_admin", "agency_member"])),
    db: AsyncSession = Depends(get_db),
):
    """Criar novo contrato com cliente."""
    service = FinancialService(db)
    return await service.create_contract(current_user.agency_id, data)


@router.post("/invoices", response_model=InvoiceResponse, status_code=201)
async def create_invoice(
    data: InvoiceCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Criar nova fatura (recurring, one_time ou redo)."""
    service = FinancialService(db)
    return await service.create_invoice(current_user.agency_id, data)


@router.patch("/invoices/{invoice_id}/mark-paid", response_model=InvoiceResponse)
async def mark_paid(
    invoice_id: uuid.UUID,
    data: InvoiceMarkPaid,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Marcar fatura como paga com data e método de pagamento."""
    service = FinancialService(db)
    return await service.mark_invoice_paid(invoice_id, current_user.agency_id, data)


@router.get("/profitability/{client_id}", response_model=ProfitabilityResponse)
async def get_profitability(
    client_id: uuid.UUID,
    period_start: Optional[date] = Query(None),
    period_end: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Calcular rentabilidade por cliente cruzando contrato com timesheets."""
    service = FinancialService(db)
    return await service.get_profitability(
        current_user.agency_id, client_id, period_start, period_end
    )
