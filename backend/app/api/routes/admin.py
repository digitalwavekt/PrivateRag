from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import require_role
from app.core.db import get_session
from app.core.security import hash_password, new_api_key
from app.models import ApiKey, AuditLog, User
from app.schemas import ApiKeyCreateRequest

router = APIRouter()


@router.get("/users")
async def users(_: User = Depends(require_role("admin")), session: AsyncSession = Depends(get_session)) -> list[dict]:
    rows = await session.scalars(select(User))
    return [{"id": u.id, "email": u.email, "role": u.role, "workspace_id": u.workspace_id, "active": u.is_active} for u in rows]


@router.post("/users")
async def create_user(email: str, password: str, role: str, admin: User = Depends(require_role("admin")), session: AsyncSession = Depends(get_session)) -> dict:
    user = User(email=email.lower(), password_hash=hash_password(password), role=role, workspace_id=admin.workspace_id)
    session.add(user)
    await session.commit()
    return {"id": user.id, "email": user.email, "role": user.role}


@router.get("/audit-logs")
async def audit_logs(admin: User = Depends(require_role("admin")), session: AsyncSession = Depends(get_session)) -> list[dict]:
    rows = await session.scalars(select(AuditLog).where(AuditLog.workspace_id == admin.workspace_id).limit(100))
    return [{"action": row.action, "target_type": row.target_type, "created_at": row.created_at, "meta": row.meta} for row in rows]


@router.post("/api-keys")
async def create_api_key(payload: ApiKeyCreateRequest, user: User = Depends(require_role("admin", "developer")), session: AsyncSession = Depends(get_session)) -> dict:
    raw, hashed = new_api_key()
    key = ApiKey(user_id=user.id, workspace_id=user.workspace_id, name=payload.name, key_hash=hashed)
    session.add(key)
    await session.commit()
    return {"id": key.id, "name": key.name, "api_key": raw}

