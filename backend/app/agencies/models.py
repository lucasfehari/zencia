from sqlalchemy import Column, String, Text, ForeignKey, Enum, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB
from sqlalchemy.orm import relationship
import uuid
import enum
from app.shared.base_models import BaseModel


class UserRole(str, enum.Enum):
    AGENCY_ADMIN = "agency_admin"
    AGENCY_MEMBER = "agency_member"
    CLIENT = "client"


class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    PENDING = "pending"


class Agency(BaseModel):
    __tablename__ = "agencies"

    name = Column(String(255), nullable=False)
    cnpj = Column(String(18), unique=True, nullable=True)
    address = Column(Text, nullable=True)
    contact_email = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=True)
    plan = Column(String(50), default="trial", nullable=False)
    white_label_config = Column(JSONB, default={}, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    users = relationship("User", back_populates="agency", lazy="dynamic")
    clients = relationship("Client", back_populates="agency", lazy="dynamic")
    projects = relationship("Project", back_populates="agency", lazy="dynamic")
    workflows = relationship("Workflow", back_populates="agency", lazy="dynamic")


class User(BaseModel):
    __tablename__ = "users"

    agency_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("agencies.id", ondelete="CASCADE"),
        nullable=False,
    )
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.AGENCY_MEMBER, nullable=False)
    avatar_url = Column(String(512), nullable=True)
    status = Column(Enum(UserStatus), default=UserStatus.PENDING, nullable=False)
    cost_per_hour = Column(String(20), nullable=True)  # Para cálculo de rentabilidade

    agency = relationship("Agency", back_populates="users")
    timesheets = relationship("Timesheet", back_populates="user", lazy="dynamic")
    assigned_tasks = relationship(
        "Task",
        back_populates="assigned_to",
        foreign_keys="Task.assigned_to_user_id",
        lazy="dynamic",
    )


class AgencyInvite(BaseModel):
    __tablename__ = "agency_invites"

    agency_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("agencies.id", ondelete="CASCADE"),
        nullable=False,
    )
    email = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.AGENCY_MEMBER, nullable=False)
    token = Column(String(255), unique=True, nullable=False)
    expires_at = Column(String(50), nullable=False)
    accepted_at = Column(String(50), nullable=True)
