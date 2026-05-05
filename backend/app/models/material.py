from datetime import datetime
from pydantic import BaseModel

class Material(BaseModel):
    id: int
    name: str
    quantity: float
    unit: str
    cost: float
