from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.agencies.models import Agency, User, AgencyInvite, UserRole, UserStatus
from app.core.security import get_password_hash
from app.core.exceptions import ConflictError, NotFoundError
from .schemas import RegisterRequest, InviteCreate
import uuid
import secrets
from datetime import datetime, timedelta, timezone


class AgencyService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def register(self, data: RegisterRequest) -> dict:
        """Registrar nova agência com usuário admin."""
        # Verificar email único
        existing = await self.db.execute(select(User).where(User.email == data.email))
        if existing.scalar_one_or_none():
            raise ConflictError("Este email já está cadastrado")

        # Criar agência
        agency = Agency(
            name=data.agency_name,
            contact_email=data.email,
        )
        self.db.add(agency)
        await self.db.flush()

        # Criar usuário admin
        user = User(
            agency_id=agency.id,
            name=data.user_name,
            email=data.email,
            password_hash=get_password_hash(data.password),
            role=UserRole.AGENCY_ADMIN,
            status=UserStatus.ACTIVE,
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(agency)
        await self.db.refresh(user)
        return {"agency": agency, "user": user}

    async def get_agency_users(self, agency_id: uuid.UUID) -> list:
        """Listar todos os usuários da agência."""
        result = await self.db.execute(
            select(User).where(User.agency_id == agency_id)
        )
        return result.scalars().all()

    async def invite_member(self, agency_id: uuid.UUID, data: InviteCreate) -> AgencyInvite:
        """Criar convite para novo membro da agência."""
        token = secrets.token_urlsafe(32)
        expires_at = (datetime.now(timezone.utc) + timedelta(days=7)).isoformat()
        invite = AgencyInvite(
            agency_id=agency_id,
            email=data.email,
            role=UserRole(data.role),
            token=token,
            expires_at=expires_at,
        )
        self.db.add(invite)
        await self.db.commit()
        return invite
