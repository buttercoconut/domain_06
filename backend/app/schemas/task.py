from datetime import datetime
from pydantic import BaseModel

class TaskCreate(BaseModel):
    name: str
    description: str
    start_date: datetime
    end_date: datetime

class TaskRead(TaskCreate):
    id: int
    progress: float
