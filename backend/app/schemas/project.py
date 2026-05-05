# app/schemas/project.py
from datetime import date
from pydantic import BaseModel, Field

class ProjectBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: str | None = None
    start_date: date | None = None
    end_date: date | None = None

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(ProjectBase):
    pass

class ProjectRead(ProjectBase):
    id: int

    class Config:
        orm_mode = True
