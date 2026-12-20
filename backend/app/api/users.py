from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from app.schemas.user import UserOut
from app.core.security import decode_token
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
import uuid

from app.models.user import User
from app.api.dependencies import CurrentUser

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserOut)
async def get_my_profile(current_user: CurrentUser):
    return current_user


