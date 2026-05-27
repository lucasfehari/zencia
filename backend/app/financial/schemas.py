from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
from decimal import Decimal
import uuid


class ContractCreate(BaseModel):
    client_id: uuid.UUID
    type: str  # fee, project, retainer
    value: Decimal
    currency: str = "BRL"
    start_date: date
    end_date: Optional[date] = None
    recurrence_interval: Optional[str] = None
    description: Optional[str] = None


class ContractResponse(BaseModel):
    id: uuid.UUID
    client_id: uuid.UUID
    type: str
    value: Decimal
    currency: str
    start_date: date
    end_date: Optional[date]
    recurrence_interval: Optional[str]
    status: str
    description: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


class InvoiceCreate(BaseModel):
    client_id: uuid.UUID
    project_id: Optional[uuid.UUID] = None
    contract_id: Optional[uuid.UUID] = None
    amount: Decimal
    type: str  # recurring, one_time, redo
    due_date: date
    notes: Optional[str] = None


class InvoiceResponse(BaseModel):
    id: uuid.UUID
    client_id: uuid.UUID
    project_id: Optional[uuid.UUID]
    amount: Decimal
    currency: str
    type: str
    due_date: date
    paid_date: Optional[date]
    status: str
    notes: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


class InvoiceMarkPaid(BaseModel):
    paid_date: date
    payment_method: Optional[str] = None


class ProfitabilityResponse(BaseModel):
    client_id: uuid.UUID
    client_name: str
    period_start: Optional[date]
    period_end: Optional[date]
    contract_value: Decimal
    total_hours_worked: float
    estimated_cost: Decimal
    gross_profit: Decimal
    profit_margin_percent: float
    tasks_count: int
    timesheets_count: int
