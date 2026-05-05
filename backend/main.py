from fastapi import FastAPI
from app.api import tasks, materials, safety

app = FastAPI(title="Construction Project Management API")

app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
app.include_router(materials.router, prefix="/materials", tags=["materials"])
app.include_router(safety.router, prefix="/safety", tags=["safety"])
