from datetime import UTC, datetime, timedelta
from secrets import token_urlsafe
from uuid import uuid4

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def create_token(subject: str, token_type: str, minutes: int | None = None, days: int | None = None) -> str:
    now = datetime.now(UTC)
    expiry = now + (timedelta(days=days) if days else timedelta(minutes=minutes or settings.access_token_minutes))
    payload = {"sub": subject, "typ": token_type, "iat": now, "exp": expiry, "jti": str(uuid4())}
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
    except JWTError as exc:
        raise ValueError("Invalid token") from exc


def new_api_key() -> tuple[str, str]:
    raw = f"dw_{token_urlsafe(32)}"
    return raw, pwd_context.hash(raw)

def verify_secret(raw: str, hashed: str) -> bool:
    return pwd_context.verify(raw, hashed)

