from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import current_user
from app.core.db import get_session
from app.models import Decision, User
from app.schemas import DecisionRequest
from app.services.decision_engine import make_decision

router = APIRouter()


@router.post("/decision")
@router.post("/api/decision")
async def decision(payload: DecisionRequest, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)) -> dict:
    recommendation = make_decision(payload.prompt, payload.domain)
    session.add(Decision(workspace_id=user.workspace_id, user_id=user.id, prompt=payload.prompt, recommendation=recommendation))
    await session.commit()
    return recommendation

