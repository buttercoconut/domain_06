# app/schemas/phase.py
from datetime import date
from pydantic import BaseModel, Field

class PhaseBase(BaseModel):
    project_id: int
    name: str = Field(..., max_length=100)
    start_date: date | None = None
    end_date: date | None = None
    status: str | None = "planned"

class PhaseCreate(PhaseBase):
    pass

class PhaseUpdate(PhaseBase):
    pass

class PhaseRead(PhaseBase):
    id: int

    class Config:
        orm_mode = True
