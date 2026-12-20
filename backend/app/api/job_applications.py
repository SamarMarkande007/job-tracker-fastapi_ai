from typing import Annotated

from fastapi import APIRouter, Depends, status, Query
from sqlalchemy import select
from app.schemas.job_application import JobApplicationCreate, JobApplicationOut, JobApplicationUpdate
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.job_application import JobApplication
from app.api.dependencies import CurrentUser, MyApplication

from app.schemas.job_application import Status

router = APIRouter(prefix="/applications", tags=["job applications"])


@router.post("", response_model=JobApplicationOut, status_code=status.HTTP_201_CREATED)
async def create_application(
    application_in: JobApplicationCreate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)]
    ):

    application = JobApplication(
        user_id = current_user.id,
        company_name = application_in.company_name,
        job_title = application_in.job_title,
        job_description = application_in.job_description,
        job_url = str(application_in.job_url),
        status = application_in.status,
        notes = application_in.notes,
    )


    db.add(application) #staging
    await db.commit()
    await db.refresh(application)
    return application


@router.get("", response_model=list[JobApplicationOut])
async def list_applications(
    current_user: CurrentUser, 
    db: Annotated[AsyncSession, Depends(get_db)],
    status: Status | None = None,
    skip: Annotated[int, Query(ge=0)] =  0,    
    limit: Annotated[int, Query(ge=1, le=100)] =  2,    
    ):

    query = (
        select(JobApplication)
        .where(JobApplication.user_id == current_user.id)
        .order_by(JobApplication.created_at.desc())
    )
    if status is not None:
        query = query.where(JobApplication.status == status)

    query = query.offset(skip).limit(limit)

    result = await db.execute(query)
    return result.scalars().all()



@router.get("/{application_id}", response_model=JobApplicationOut)
async def get_application(application: MyApplication):
    return application



@router.patch("/{application_id}", response_model=JobApplicationOut)
async def update_application(
    application_in: JobApplicationUpdate,
    application: MyApplication,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    changes = application_in.model_dump(exclude_unset=True)

    if "job_url" in changes and changes["job_url"] is not None:
        changes["job_url"] = str(changes["job_url"])

    for field, value in changes.items():
        setattr(application,field,value)

    await db.commit()
    await db.refresh(application)
    return application


@router.delete("/{application_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_application(
    application: MyApplication,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await db.delete(application)
    await db.commit()