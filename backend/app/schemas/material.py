from datetime import datetime
from pydantic import BaseModel

class MaterialCreate(BaseModel):
    name: str
    quantity: float
    unit: str
    cost: float

class MaterialRead(MaterialCreate):
    id: int
