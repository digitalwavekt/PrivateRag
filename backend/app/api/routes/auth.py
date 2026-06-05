from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.db import get_session
from app.core.security import create_token, verify_password
from app.models import User
from app.schemas import LoginRequest, TokenPair

router = APIRouter()


@router.post("/login", response_model=TokenPair)
async def login(payload: LoginRequest, session: AsyncSession = Depends(get_session)) -> TokenPair:
    user = await session.scalar(select(User).where(User.email == payload.email.lower()))
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(401, "Invalid email or password")
    return TokenPair(
        access_token=create_token(user.id, "access", minutes=settings.access_token_minutes),
        refresh_token=create_token(user.id, "refresh", days=settings.refresh_token_days),
    )


@router.post("/refresh", response_model=TokenPair)
async def refresh(refresh_token: str, session: AsyncSession = Depends(get_session)) -> TokenPair:
    from app.core.security import decode_token

    payload = decode_token(refresh_token)
    if payload.get("typ") != "refresh":
        raise HTTPException(401, "Invalid refresh token")
    user = await session.get(User, payload["sub"])
    if not user or not user.is_active:
        raise HTTPException(401, "Inactive user")
    return TokenPair(
        access_token=create_token(user.id, "access", minutes=settings.access_token_minutes),
        refresh_token=create_token(user.id, "refresh", days=settings.refresh_token_days),
    )


@router.post("/logout")
async def logout() -> dict:
    return {"status": "ok"}

