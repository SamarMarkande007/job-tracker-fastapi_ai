from enum import StrEnum
import uuid
from datetime import datetime

from pydantic import Field, HttpUrl, BaseModel, ConfigDict


class Status(StrEnum):
    SAVED = "saved"
    APPLIED = "applied"
    INTERVIEWING = "interviewing"
    OFFER = "offer"
    REJECTED = "rejected"


# This is what user sends to create job application
class JobApplicationCreate(BaseModel):
    company_name: str       = Field(min_length=1, max_length=200)
    job_title: str          = Field(min_length=1, max_length=200)
    job_description: str    = Field(min_length=1, max_length=10000)
    job_url: HttpUrl        = Field(max_length=1000)
    status: Status          = Status.SAVED
    notes: str | None       = Field(default=None, max_length=1000)


# This is what user sends to update job application
class JobApplicationUpdate(BaseModel):
    company_name: str | None    = Field(min_length=1, max_length=200, default=None)
    job_title: str | None       = Field(min_length=1, max_length=200, default= None)
    job_description: str | None = Field(min_length=1, max_length=10000, default=None)
    job_url: HttpUrl | None     = Field(max_length=1000, default=None)
    status: Status | None       = None
    notes: str | None           = Field(default=None, max_length=1000)



# This is what we send back as response
class JobApplicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    company_name: str
    job_title: str
    job_description: str
    job_url: str
    status: Status
    notes: str | None
    created_at: datetime
    updated_at: datetime