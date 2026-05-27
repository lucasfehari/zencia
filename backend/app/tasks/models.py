from sqlalchemy import Column, String, Text, ForeignKey, Enum, Date, Integer, Boolean, Numeric
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB
from sqlalchemy.orm import relationship
import enum
from app.shared.base_models import BaseModel


class TaskStatus(str, enum.Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    DONE = "done"
    BLOCKED = "blocked"


class TaskPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Task(BaseModel):
    __tablename__ = "tasks"

    project_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    workflow_step_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("workflow_steps.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    assigned_to_user_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    created_by_user_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )

    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    briefing = Column(Text, nullable=True)
    status = Column(Enum(TaskStatus), default=TaskStatus.TODO, nullable=False)
    priority = Column(Enum(TaskPriority), default=TaskPriority.MEDIUM, nullable=False)
    due_date = Column(Date, nullable=True)
    estimated_hours = Column(Numeric(6, 2), nullable=True)
    checklist = Column(JSONB, default=[], nullable=False)   # [{"id": uuid, "text": str, "done": bool}]
    attachments = Column(JSONB, default=[], nullable=False)  # [{"id": uuid, "name": str, "url": str, "size": int}]
    order_index = Column(Integer, default=0, nullable=False)

    project = relationship("Project", back_populates="tasks")
    workflow_step = relationship("WorkflowStep", back_populates="tasks")
    assigned_to = relationship(
        "User",
        back_populates="assigned_tasks",
        foreign_keys=[assigned_to_user_id],
    )
    timesheets = relationship("Timesheet", back_populates="task", lazy="dynamic")
    comments = relationship("TaskComment", back_populates="task", lazy="dynamic")
    approvals = relationship("Approval", back_populates="task", lazy="dynamic")


class TaskComment(BaseModel):
    __tablename__ = "task_comments"

    task_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("tasks.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    user_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    content = Column(Text, nullable=False)
    is_internal = Column(Boolean, default=True, nullable=False)


class Timesheet(BaseModel):
    __tablename__ = "timesheets"

    task_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("tasks.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    user_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    started_at = Column(String(50), nullable=False)    # ISO datetime string
    ended_at = Column(String(50), nullable=True)
    duration_minutes = Column(Integer, nullable=True)  # Calculado ao parar
    description = Column(Text, nullable=True)
    is_billable = Column(Boolean, default=True, nullable=False)

    task = relationship("Task", back_populates="timesheets")
    user = relationship("User", back_populates="timesheets")
