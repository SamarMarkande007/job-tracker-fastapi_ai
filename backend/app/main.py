from fastapi import FastAPI, Depends
from app.core.config import settings

from datetime import datetime
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.db.session import get_db
from app.api import auth, users, job_applications

app =FastAPI(title=settings.app_name)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(job_applications.router)

@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API"}


@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status":"ok", "database":"ok"}


@app.get("/about")
async def about():
    return{"app":"Job Tracker", "version":"1.0"}

