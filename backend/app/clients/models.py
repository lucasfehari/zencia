from sqlalchemy import Column, String, Text, ForeignKey, Enum, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import enum
from app.shared.base_models import BaseModel


class ClientStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    PROSPECT = "prospect"


class Client(BaseModel):
    __tablename__ = "clients"

    agency_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("agencies.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name = Column(String(255), nullable=False)
    contact_person = Column(String(255), nullable=True)
    contact_email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    status = Column(Enum(ClientStatus), default=ClientStatus.ACTIVE, nullable=False)
    notes = Column(Text, nullable=True)

    agency = relationship("Agency", back_populates="clients")
    projects = relationship("Project", back_populates="client", lazy="dynamic")
    contracts = relationship("Contract", back_populates="client", lazy="dynamic")
    invoices = relationship("Invoice", back_populates="client", lazy="dynamic")
    approvals = relationship("Approval", back_populates="client", lazy="dynamic")
