from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import timedelta
from app.agencies.models import User, UserStatus
from app.core.security import verify_password, create_access_token, create_refresh_token, decode_token
from app.core.config import settings
from app.core.exceptions import UnauthorizedError, ForbiddenError
from .schemas import LoginRequest, TokenResponse, UserResponse, AuthResponse


class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def login(self, data: LoginRequest) -> AuthResponse:
        """Autenticar usuário com email/senha e retornar tokens JWT."""
        result = await self.db.execute(
            select(User).where(User.email == data.email)
        )
        user = result.scalar_one_or_none()

        if not user or not verify_password(data.password, user.password_hash):
            raise UnauthorizedError("Email ou senha inválidos")

        if user.status == UserStatus.INACTIVE:
            raise ForbiddenError("Conta desativada. Entre em contato com o suporte.")

        # Ativar usuário pendente no primeiro login
        if user.status == UserStatus.PENDING:
            user.status = UserStatus.ACTIVE
            await self.db.commit()
            await self.db.refresh(user)

        token_data = {
            "sub": str(user.id),
            "agency_id": str(user.agency_id),
            "role": user.role.value,
        }
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)

        return AuthResponse(
            tokens=TokenResponse(
                access_token=access_token,
                refresh_token=refresh_token,
                expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            ),
            user=UserResponse.model_validate(user),
        )

    async def refresh(self, refresh_token: str) -> TokenResponse:
        """Gerar novo par de tokens a partir de um refresh token válido."""
        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise UnauthorizedError("Token de refresh inválido")

        token_data = {
            "sub": payload["sub"],
            "agency_id": payload["agency_id"],
            "role": payload["role"],
        }
        new_access_token = create_access_token(token_data)
        new_refresh_token = create_refresh_token(token_data)

        return TokenResponse(
            access_token=new_access_token,
            refresh_token=new_refresh_token,
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )
