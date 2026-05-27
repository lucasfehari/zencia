from sqlalchemy import Column, String, Text, ForeignKey, Enum, Integer
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
import enum
from app.shared.base_models import BaseModel


class ApprovalStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class Approval(BaseModel):
    __tablename__ = "approvals"

    task_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("tasks.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    client_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("clients.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    requested_by_user_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )

    status = Column(Enum(ApprovalStatus), default=ApprovalStatus.PENDING, nullable=False)
    comments = Column(Text, nullable=True)
    version_number = Column(Integer, default=1, nullable=False)
    approval_date = Column(String(50), nullable=True)
    token = Column(String(512), unique=True, nullable=True)  # Token de acesso único para o cliente

    task = relationship("Task", back_populates="approvals")
    client = relationship("Client", back_populates="approvals")
    assets = relationship(
        "ApprovalAsset",
        back_populates="approval",
        cascade="all, delete-orphan",
    )


class ApprovalAsset(BaseModel):
    __tablename__ = "approval_assets"

    approval_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("approvals.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    file_url = Column(String(512), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_type = Column(String(100), nullable=False)
    thumbnail_url = Column(String(512), nullable=True)
    file_size = Column(Integer, nullable=True)

    approval = relationship("Approval", back_populates="assets")
