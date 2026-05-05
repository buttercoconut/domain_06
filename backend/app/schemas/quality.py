# app/schemas/quality.py
from datetime import date
from pydantic import BaseModel, Field

class QualityCheckBase(BaseModel):
    phase_id: int
    inspector: str
    date: date
    result: str
    remarks: str | None = None

class QualityCheckCreate(QualityCheckBase):
    pass

class QualityCheckUpdate(QualityCheckBase):
    pass

class QualityCheckRead(QualityCheckBase):
    id: int

    class Config:
        orm_mode = True
