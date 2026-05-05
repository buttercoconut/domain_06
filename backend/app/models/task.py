from datetime import datetime
from pydantic import BaseModel

class Task(BaseModel):
    id: int
    name: str
    description: str
    start_date: datetime
    end_date: datetime
    progress: float
