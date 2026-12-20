from typing import Annotated
import uuid

from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.user import User
from app.core.security import decode_token
from app.schemas import token
from app.models.job_application import JobApplication

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)]):
    user_id = decode_token(token, "access")
            
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return await db.get(User, uuid.UUID(user_id))


CurrentUser = Annotated[User, Depends(get_current_user)]



async def get_my_application(
        application_id: uuid.UUID,
        current_user: CurrentUser,
        db: Annotated[AsyncSession, Depends(get_db)]
) -> JobApplication:
    result = await db.execute(
        select(JobApplication).where(
            JobApplication.id == application_id,
            JobApplication.user_id == current_user.id
        )
    )
    application = result.scalar_one_or_none()

    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")

    return application


MyApplication = Annotated[JobApplication, Depends(get_my_application)]
