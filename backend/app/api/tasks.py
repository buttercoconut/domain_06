from fastapi import APIRouter, Depends
from app.schemas.task import TaskCreate, TaskRead
from app.services.task_service import TaskService

router = APIRouter()

@router.post("/", response_model=TaskRead)
def create_task(task: TaskCreate, service: TaskService = Depends()):
    return service.create_task(task)

@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, service: TaskService = Depends()):
    return service.get_task(task_id)
