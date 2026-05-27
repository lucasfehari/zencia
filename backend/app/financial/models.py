from sqlalchemy import Column, String, Text, ForeignKey, Enum, Date, Numeric, Boolean, Integer
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import enum
from app.shared.base_models import BaseModel


class ContractType(str, enum.Enum):
    FEE = "fee"
    PROJECT = "project"
    RETAINER = "retainer"


class ContractStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class InvoiceStatus(str, enum.Enum):
    PENDING = "pending"
    PAID = "paid"
    OVERDUE = "overdue"
    CANCELLED = "cancelled"


class InvoiceType(str, enum.Enum):
    RECURRING = "recurring"
    ONE_TIME = "one_time"
    REDO = "redo"  # Refação não coberta pelo contrato


class Contract(BaseModel):
    __tablename__ = "contracts"

    agency_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("agencies.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    client_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("clients.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    type = Column(Enum(ContractType), nullable=False)
    value = Column(Numeric(12, 2), nullable=False)
    currency = Column(String(3), default="BRL", nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    recurrence_interval = Column(String(20), nullable=True)  # monthly, quarterly, yearly
    status = Column(Enum(ContractStatus), default=ContractStatus.DRAFT, nullable=False)
    description = Column(Text, nullable=True)

    client = relationship("Client", back_populates="contracts")
    invoices = relationship("Invoice", back_populates="contract", lazy="dynamic")
    projects = relationship(
        "Project",
        back_populates="contract",
        foreign_keys="Project.contract_id",
        lazy="dynamic",
    )


class Invoice(BaseModel):
    __tablename__ = "invoices"

    agency_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("agencies.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    client_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("clients.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    project_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("projects.id", ondelete="SET NULL"),
        nullable=True,
    )
    contract_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("contracts.id", ondelete="SET NULL"),
        nullable=True,
    )

    amount = Column(Numeric(12, 2), nullable=False)
    currency = Column(String(3), default="BRL", nullable=False)
    type = Column(Enum(InvoiceType), nullable=False)
    due_date = Column(Date, nullable=False)
    paid_date = Column(Date, nullable=True)
    status = Column(Enum(InvoiceStatus), default=InvoiceStatus.PENDING, nullable=False)
    payment_method = Column(String(50), nullable=True)
    notes = Column(Text, nullable=True)

    client = relationship("Client", back_populates="invoices")
    project = relationship("Project", back_populates="invoices")
    contract = relationship("Contract", back_populates="invoices")
