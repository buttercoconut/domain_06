from datetime import datetime
from pydantic import BaseModel

class SafetyCheck(BaseModel):
    id: int
    task_id: int
    inspector: str
    date: datetime
    status: str
    notes: str
