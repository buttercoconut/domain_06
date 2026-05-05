from typing import Dict
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskRead

class TaskService:
    _db: Dict[int, Task] = {}
    _id_counter: int = 1

    def create_task(self, task_create: TaskCreate) -> TaskRead:
        task = Task(
            id=self._id_counter,
            name=task_create.name,
            description=task_create.description,
            start_date=task_create.start_date,
            end_date=task_create.end_date,
            progress=0.0,
        )
        self._db[self._id_counter] = task
        self._id_counter += 1
        return TaskRead(**task.dict())

    def get_task(self, task_id: int) -> TaskRead:
        task = self._db.get(task_id)
        if not task:
            raise ValueError("Task not found")
        return TaskRead(**task.dict())
