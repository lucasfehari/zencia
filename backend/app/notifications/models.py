from sqlalchemy import Column, String, Text, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB
from sqlalchemy.orm import relationship
from app.shared.base_models import BaseModel


class Notification(BaseModel):
    __tablename__ = "notifications"

    user_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    type = Column(String(100), nullable=False)   # task_assigned, task_moved, approval_requested, etc.
    title = Column(String(255), nullable=False)
    body = Column(Text, nullable=True)
    data = Column(JSONB, default={}, nullable=False)  # Dados extras (task_id, project_id, etc.)
    read_at = Column(String(50), nullable=True)

    user = relationship("User", foreign_keys=[user_id])
