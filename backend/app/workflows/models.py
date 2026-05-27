from sqlalchemy import Column, String, Text, ForeignKey, Integer, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB
from sqlalchemy.orm import relationship
from app.shared.base_models import BaseModel


class Workflow(BaseModel):
    __tablename__ = "workflows"

    agency_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("agencies.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    is_template = Column(Boolean, default=False, nullable=False)

    agency = relationship("Agency", back_populates="workflows")
    steps = relationship(
        "WorkflowStep",
        back_populates="workflow",
        order_by="WorkflowStep.order_index",
        cascade="all, delete-orphan",
    )


class WorkflowStep(BaseModel):
    __tablename__ = "workflow_steps"

    workflow_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("workflows.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name = Column(String(255), nullable=False)
    order_index = Column(Integer, nullable=False)
    responsible_role = Column(String(50), nullable=True)
    requires_client_approval = Column(Boolean, default=False, nullable=False)
    auto_assign_rule = Column(JSONB, default={}, nullable=False)
    color = Column(String(7), default="#7C3AED", nullable=False)

    workflow = relationship("Workflow", back_populates="steps")
    tasks = relationship("Task", back_populates="workflow_step", lazy="dynamic")
    automations = relationship(
        "WorkflowAutomation",
        back_populates="step",
        cascade="all, delete-orphan",
    )


class WorkflowAutomation(BaseModel):
    __tablename__ = "workflow_automations"

    workflow_step_id = Column(
        PG_UUID(as_uuid=True),
        ForeignKey("workflow_steps.id", ondelete="CASCADE"),
        nullable=False,
    )
    trigger_event = Column(String(100), nullable=False)  # e.g. "task_completed", "task_moved_in"
    action_type = Column(String(100), nullable=False)    # e.g. "assign_user", "send_notification", "move_to_step"
    action_config = Column(JSONB, default={}, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    step = relationship("WorkflowStep", back_populates="automations")
