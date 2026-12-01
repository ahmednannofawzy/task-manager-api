from fastapi import APIRouter, status
from pydantic import BaseModel
from app.services import task_service

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])


class TaskCreate(BaseModel):
    title: str
    description: str | None = ""
    status: str = "todo"
    priority: str = "medium"


class TaskStatusUpdate(BaseModel):
    status: str


@router.get("")
def get_all_tasks(status_filter: str | None = None, priority: str | None = None):
    data = task_service.list_tasks(status=status_filter, priority=priority)
    return {"count": len(data), "data": data}


@router.get("/{task_id}")
def get_task(task_id: int):
    task = task_service.get_task_by_id(task_id)
    return {"data": task}


@router.post("", status_code=status.HTTP_201_CREATED)
def create_new_task(payload: TaskCreate):
    task = task_service.create_task(payload.model_dump())
    return {"message": "Task created", "data": task}


@router.patch("/{task_id}/status")
def patch_task_status(task_id: int, payload: TaskStatusUpdate):
    task = task_service.update_task_status(task_id, payload.status)
    return {"message": "Task status updated", "data": task}


@router.delete("/{task_id}")
def remove_task(task_id: int):
    task_service.delete_task(task_id)
    return {"message": f"Task {task_id} deleted"}