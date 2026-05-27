"""Tasks router — Kanban, CRUD, timer de timesheet."""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime, date
from decimal import Decimal
import uuid

from app.core.database import get_db
from app.core.exceptions import NotFoundError
from app.auth.dependencies import get_current_user
from app.agencies.models import User
from app.tasks.models import Task, TaskStatus, TaskPriority, Timesheet, TaskComment

router = APIRouter(prefix="/tasks", tags=["tasks"])

# ── Schemas ──────────────────────────────────────────────────

class TaskCreate(BaseModel):
    project_id: uuid.UUID
    title: str
    description: Optional[str] = None
    briefing: Optional[str] = None
    workflow_step_id: Optional[uuid.UUID] = None
    assigned_to_user_id: Optional[uuid.UUID] = None
    due_date: Optional[date] = None
    estimated_hours: Optional[Decimal] = None
    priority: str = "medium"

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    workflow_step_id: Optional[uuid.UUID] = None
    assigned_to_user_id: Optional[uuid.UUID] = None
    due_date: Optional[date] = None
    estimated_hours: Optional[Decimal] = None
    order_index: Optional[int] = None

class TaskResponse(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    title: str
    description: Optional[str]
    status: str
    priority: str
    workflow_step_id: Optional[uuid.UUID]
    assigned_to_user_id: Optional[uuid.UUID]
    due_date: Optional[date]
    estimated_hours: Optional[Decimal]
    order_index: int
    created_at: datetime
    model_config = {"from_attributes": True}

class TimesheetStart(BaseModel):
    description: Optional[str] = None
    is_billable: bool = True

class CommentCreate(BaseModel):
    content: str
    is_internal: bool = True

class CommentResponse(BaseModel):
    id: uuid.UUID
    task_id: uuid.UUID
    user_id: Optional[uuid.UUID]
    content: str
    is_internal: bool
    created_at: datetime
    model_config = {"from_attributes": True}

# ── Endpoints ────────────────────────────────────────────────

@router.get("", response_model=List[TaskResponse])
async def list_tasks(
    project_id: Optional[uuid.UUID] = Query(None),
    assigned_to_me: bool = Query(False),
    status: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    from app.projects.models import Project
    # Filtrar tasks da agência via join com projeto
    q = (
        select(Task)
        .join(Project, Project.id == Task.project_id)
        .where(Project.agency_id == current_user.agency_id)
    )
    if project_id:
        q = q.where(Task.project_id == project_id)
    if assigned_to_me:
        q = q.where(Task.assigned_to_user_id == current_user.id)
    if status:
        q = q.where(Task.status == status)
    result = await db.execute(q.order_by(Task.order_index, Task.created_at.desc()))
    return result.scalars().all()


@router.post("", response_model=TaskResponse, status_code=201)
async def create_task(
    data: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    task = Task(
        created_by_user_id=current_user.id,
        status=TaskStatus.TODO,
        priority=TaskPriority(data.priority),
        **{k: v for k, v in data.model_dump().items() if k != "priority"},
    )
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    from app.projects.models import Project
    result = await db.execute(
        select(Task)
        .join(Project, Project.id == Task.project_id)
        .where(and_(Task.id == task_id, Project.agency_id == current_user.agency_id))
    )
    task = result.scalar_one_or_none()
    if not task:
        raise NotFoundError("Tarefa")
    return task


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: uuid.UUID,
    data: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    from app.projects.models import Project
    result = await db.execute(
        select(Task)
        .join(Project, Project.id == Task.project_id)
        .where(and_(Task.id == task_id, Project.agency_id == current_user.agency_id))
    )
    task = result.scalar_one_or_none()
    if not task:
        raise NotFoundError("Tarefa")
    for field, value in data.model_dump(exclude_none=True).items():
        if field == "status":
            value = TaskStatus(value)
        elif field == "priority":
            value = TaskPriority(value)
        setattr(task, field, value)
    await db.commit()
    await db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=204)
async def delete_task(
    task_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    from app.projects.models import Project
    result = await db.execute(
        select(Task)
        .join(Project, Project.id == Task.project_id)
        .where(and_(Task.id == task_id, Project.agency_id == current_user.agency_id))
    )
    task = result.scalar_one_or_none()
    if not task:
        raise NotFoundError("Tarefa")
    await db.delete(task)
    await db.commit()


# ── Timer / Timesheet ────────────────────────────────────────

@router.post("/{task_id}/timer/start")
async def start_timer(
    task_id: uuid.UUID,
    data: TimesheetStart,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Inicia o timer de trabalho para uma task."""
    from datetime import timezone
    ts = Timesheet(
        task_id=task_id,
        user_id=current_user.id,
        started_at=datetime.now(timezone.utc).isoformat(),
        description=data.description,
        is_billable=data.is_billable,
    )
    db.add(ts)
    await db.commit()
    await db.refresh(ts)
    return {"timesheet_id": str(ts.id), "started_at": ts.started_at}


@router.post("/{task_id}/timer/{timesheet_id}/stop")
async def stop_timer(
    task_id: uuid.UUID,
    timesheet_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Para o timer e calcula a duração em minutos."""
    from datetime import timezone
    result = await db.execute(
        select(Timesheet).where(
            and_(Timesheet.id == timesheet_id, Timesheet.user_id == current_user.id)
        )
    )
    ts = result.scalar_one_or_none()
    if not ts:
        raise NotFoundError("Timesheet")
    now = datetime.now(timezone.utc)
    ts.ended_at = now.isoformat()
    started = datetime.fromisoformat(ts.started_at)
    if started.tzinfo is None:
        from datetime import timezone
        started = started.replace(tzinfo=timezone.utc)
    ts.duration_minutes = int((now - started).total_seconds() / 60)
    await db.commit()
    return {"duration_minutes": ts.duration_minutes}


# ── Comentários ──────────────────────────────────────────────

@router.get("/{task_id}/comments", response_model=List[CommentResponse])
async def list_comments(
    task_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(TaskComment)
        .where(TaskComment.task_id == task_id)
        .order_by(TaskComment.created_at)
    )
    return result.scalars().all()


@router.post("/{task_id}/comments", response_model=CommentResponse, status_code=201)
async def add_comment(
    task_id: uuid.UUID,
    data: CommentCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    comment = TaskComment(
        task_id=task_id,
        user_id=current_user.id,
        content=data.content,
        is_internal=data.is_internal,
    )
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return comment
