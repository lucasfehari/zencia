from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from .service import AuthService
from .schemas import LoginRequest, TokenResponse, RefreshRequest, AuthResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=AuthResponse)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    """Autenticar usuário e retornar tokens JWT."""
    service = AuthService(db)
    return await service.login(data)


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(data: RefreshRequest, db: AsyncSession = Depends(get_db)):
    """Renovar access token usando refresh token."""
    service = AuthService(db)
    return await service.refresh(data.refresh_token)


@router.post("/logout")
async def logout():
    """Logout — cliente deve descartar os tokens localmente."""
    return {"message": "Logout realizado com sucesso"}
