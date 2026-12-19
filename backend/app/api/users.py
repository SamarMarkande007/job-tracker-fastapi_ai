from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from app.schemas.user import UserOut
from app.core.security import decode_token
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
import uuid

from app.models.user import User


router = APIRouter(prefix="/users", tags=["users"])


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.get("/me", response_model=UserOut)
async def get_my_profile(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[ AsyncSession, Depends(get_db)]):
    print("My Profile Endpoint")
    user_id = decode_token(token, "access")

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    user = await db.get(User, uuid.UUID(user_id))
    return user


