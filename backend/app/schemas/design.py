# app/schemas/design.py
from datetime import date
from pydantic import BaseModel, Field

class DesignChangeBase(BaseModel):
    phase_id: int
    change_description: str
    requested_by: str
    date_requested: date
    status: str | None = "pending"

class DesignChangeCreate(DesignChangeBase):
    pass

class DesignChangeUpdate(DesignChangeBase):
    pass

class DesignChangeRead(DesignChangeBase):
    id: int

    class Config:
        orm_mode = True
