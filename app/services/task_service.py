from datetime import datetime, timezone
from fastapi import HTTPException
from app.data.tasks_data import tasks

VALID_STATUSES = {"todo", "in_progress", "done"}
VALID_PRIORITIES = {"low", "medium", "high"}


def _validate_status(status: str) -> None:
    if status not in VALID_STATUSES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status '{status}'. Allowed values: {sorted(VALID_STATUSES)}",
        )


def _validate_priority(priority: str) -> None:
    if priority not in VALID_PRIORITIES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid priority '{priority}'. Allowed values: {sorted(VALID_PRIORITIES)}",
        )


def list_tasks(status: str | None = None, priority: str | None = None) -> list[dict]:
    result = tasks

    if status is not None:
        _validate_status(status)
        result = [t for t in result if t["status"] == status]

    if priority is not None:
        _validate_priority(priority)
        result = [t for t in result if t["priority"] == priority]

    return result


def get_task_by_id(task_id: int) -> dict:
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


def create_task(payload: dict) -> dict:
    title = (payload.get("title") or "").strip()
    if not title:
        raise HTTPException(status_code=400, detail="Title is required")

    status = payload.get("status", "todo")
    priority = payload.get("priority", "medium")
    _validate_status(status)
    _validate_priority(priority)

    next_id = max((t["id"] for t in tasks), default=0) + 1
    completed_at = (
        datetime.now(timezone.utc).isoformat() if status == "done" else None
    )

    new_task = {
        "id": next_id,
        "title": title,
        "description": (payload.get("description") or "").strip(),
        "status": status,
        "priority": priority,
        "completed_at": completed_at,
    }
    tasks.append(new_task)
    return new_task


def update_task_status(task_id: int, new_status: str) -> dict:
    _validate_status(new_status)
    task = get_task_by_id(task_id)

    current_status = task["status"]
    if current_status == "done" and new_status == "done":
        raise HTTPException(status_code=400, detail="Task is already completed")

    task["status"] = new_status
    if new_status == "done":
        task["completed_at"] = datetime.now(timezone.utc).isoformat()
    else:
        task["completed_at"] = None

    return task


def delete_task(task_id: int) -> None:
    task = get_task_by_id(task_id)
    tasks.remove(task)