from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
import jwt
from app.core.config import settings


password_hash = PasswordHash.recommended()

ALGORITHM = "HS256"

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed_password:str) -> bool:
    return password_hash.verify(password, hashed_password)

def create_token(subject: str, token_type: str, lifetime: timedelta):
    expire = datetime.now(timezone.utc) + lifetime

    payload = {"sub": subject, "type": token_type, "exp": expire}

    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)

def create_access_token(subject: str) -> str:
    return create_token(subject, "access", timedelta(minutes=settings.access_token_expire_minutes))

def create_refresh_token(subject: str) -> str:
    return create_token(subject, "refresh", timedelta(days=settings.refresh_token_expire_days))

def decode_token(token: str, expected_type: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=ALGORITHM)
    except jwt.InvalidTokenError:
        return None

    if payload.get("type") != expected_type:
        return None

    return payload.get("sub")