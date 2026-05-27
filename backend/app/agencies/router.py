from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.core.database import get_db
from app.auth.dependencies import get_current_user, require_role
from app.agencies.models import Agency, User
from .service import AgencyService
from .schemas import RegisterRequest, AgencyResponse, UserResponse, InviteCreate

router = APIRouter(prefix="/agencies", tags=["agencies"])


@router.post("/register", response_model=dict, status_code=201)
async def register_agency(data: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """Registrar nova agência e usuário admin."""
    service = AgencyService(db)
    result = await service.register(data)
    return {"message": "Agência criada com sucesso", "agency_id": str(result["agency"].id)}


@router.get("/me", response_model=AgencyResponse)
async def get_my_agency(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retornar dados da agência do usuário logado."""
    result = await db.execute(select(Agency).where(Agency.id == current_user.agency_id))
    agency = result.scalar_one_or_none()
    return agency


@router.get("/me/users", response_model=List[UserResponse])
async def get_agency_users(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Listar todos os usuários da agência."""
    service = AgencyService(db)
    return await service.get_agency_users(current_user.agency_id)


@router.post("/me/invite")
async def invite_member(
    data: InviteCreate,
    current_user: User = Depends(require_role(["agency_admin"])),
    db: AsyncSession = Depends(get_db),
):
    """Convidar novo membro para a agência (somente admin)."""
    service = AgencyService(db)
    invite = await service.invite_member(current_user.agency_id, data)
    return {"message": f"Convite enviado para {data.email}", "token": invite.token}
