from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from decimal import Decimal
from datetime import date
from typing import Optional
import uuid
from app.financial.models import Contract, Invoice, ContractStatus, InvoiceStatus, InvoiceType
from app.clients.models import Client
from app.tasks.models import Task, Timesheet
from app.projects.models import Project
from app.core.exceptions import NotFoundError
from .schemas import ContractCreate, InvoiceCreate, InvoiceMarkPaid, ProfitabilityResponse


class FinancialService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_contract(self, agency_id: uuid.UUID, data: ContractCreate) -> Contract:
        """Criar novo contrato vinculado à agência e cliente."""
        contract = Contract(
            agency_id=agency_id,
            client_id=data.client_id,
            type=data.type,
            value=data.value,
            currency=data.currency,
            start_date=data.start_date,
            end_date=data.end_date,
            recurrence_interval=data.recurrence_interval,
            description=data.description,
        )
        self.db.add(contract)
        await self.db.commit()
        await self.db.refresh(contract)
        return contract

    async def create_invoice(self, agency_id: uuid.UUID, data: InvoiceCreate) -> Invoice:
        """Criar nova fatura com tipo (recurring, one_time, redo)."""
        invoice = Invoice(
            agency_id=agency_id,
            client_id=data.client_id,
            project_id=data.project_id,
            contract_id=data.contract_id,
            amount=data.amount,
            type=InvoiceType(data.type),
            due_date=data.due_date,
            notes=data.notes,
        )
        self.db.add(invoice)
        await self.db.commit()
        await self.db.refresh(invoice)
        return invoice

    async def mark_invoice_paid(
        self,
        invoice_id: uuid.UUID,
        agency_id: uuid.UUID,
        data: InvoiceMarkPaid,
    ) -> Invoice:
        """Marcar fatura como paga com data e método de pagamento."""
        result = await self.db.execute(
            select(Invoice).where(
                and_(Invoice.id == invoice_id, Invoice.agency_id == agency_id)
            )
        )
        invoice = result.scalar_one_or_none()
        if not invoice:
            raise NotFoundError("Fatura")
        invoice.status = InvoiceStatus.PAID
        invoice.paid_date = data.paid_date
        invoice.payment_method = data.payment_method
        await self.db.commit()
        await self.db.refresh(invoice)
        return invoice

    async def get_profitability(
        self,
        agency_id: uuid.UUID,
        client_id: uuid.UUID,
        period_start: Optional[date] = None,
        period_end: Optional[date] = None,
    ) -> ProfitabilityResponse:
        """Calcular rentabilidade de um cliente cruzando contratos e timesheets."""
        # Buscar cliente
        client_result = await self.db.execute(
            select(Client).where(
                and_(Client.id == client_id, Client.agency_id == agency_id)
            )
        )
        client = client_result.scalar_one_or_none()
        if not client:
            raise NotFoundError("Cliente")

        # Valor total dos contratos ativos
        contracts_result = await self.db.execute(
            select(func.sum(Contract.value)).where(
                and_(
                    Contract.client_id == client_id,
                    Contract.status == ContractStatus.ACTIVE,
                )
            )
        )
        contract_value = contracts_result.scalar() or Decimal("0")

        # Total de horas e custo via timesheets
        timesheets_query = (
            select(
                func.sum(Timesheet.duration_minutes).label("total_minutes"),
                func.count(Timesheet.id).label("count"),
            )
            .join(Task, Task.id == Timesheet.task_id)
            .join(Project, Project.id == Task.project_id)
            .where(Project.client_id == client_id)
        )
        if period_start:
            timesheets_query = timesheets_query.where(
                Timesheet.started_at >= period_start.isoformat()
            )
        if period_end:
            timesheets_query = timesheets_query.where(
                Timesheet.started_at <= period_end.isoformat()
            )

        ts_result = await self.db.execute(timesheets_query)
        ts_row = ts_result.one()
        total_minutes = ts_row.total_minutes or 0
        total_hours = total_minutes / 60

        # Estimativa de custo: R$ 80/hora como padrão
        DEFAULT_HOURLY_RATE = Decimal("80")
        estimated_cost = Decimal(str(total_hours)) * DEFAULT_HOURLY_RATE

        gross_profit = contract_value - estimated_cost
        profit_margin = (
            float(gross_profit / contract_value * 100) if contract_value > 0 else 0.0
        )

        # Contagem de tasks
        tasks_count_result = await self.db.execute(
            select(func.count(Task.id))
            .join(Project, Project.id == Task.project_id)
            .where(Project.client_id == client_id)
        )
        tasks_count = tasks_count_result.scalar() or 0

        return ProfitabilityResponse(
            client_id=client_id,
            client_name=client.name,
            period_start=period_start,
            period_end=period_end,
            contract_value=contract_value,
            total_hours_worked=total_hours,
            estimated_cost=estimated_cost,
            gross_profit=gross_profit,
            profit_margin_percent=profit_margin,
            tasks_count=tasks_count,
            timesheets_count=ts_row.count or 0,
        )
