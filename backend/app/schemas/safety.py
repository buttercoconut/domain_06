from datetime import datetime
from pydantic import BaseModel

class SafetyCheckCreate(BaseModel):
    task_id: int
    inspector: str
    date: datetime
    status: str
    notes: str

class SafetyCheckRead(SafetyCheckCreate):
    id: int
