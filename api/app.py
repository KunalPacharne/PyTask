from contextlib import asynccontextmanager
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from database.database import init_db
from services import task_service, search_service, notification_service
from utils.date_utils import is_overdue, is_due_today, is_upcoming


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # Runs once when the server starts
    yield


app = FastAPI(title="PyTask API", version="1.0.0", lifespan=lifespan)

# --- Pydantic Request Schemas ---
class TaskCreate(BaseModel):
    title: str
    description: str = ""
    priority: str = "Medium"
    status: str = "Pending"
    category: str = "General"
    due_date: str = ""
    completed_date: Optional[str] = None
    tags: str = ""
    notes: str = ""


class TaskUpdate(BaseModel):
    choice_number: int
    new_value: str


# --- API Endpoints ---
@app.get("/api/tasks")
def list_tasks(
    search: Optional[str] = None,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    sort_by: str = "due_date",
    reverse: bool = False,
):
    if search:
        tasks = search_service.search_tasks(search)
    else:
        tasks = search_service.filter_tasks(
            status=status, priority=priority, category=category
        )
    return search_service.sort_tasks(tasks, sort_by=sort_by, reverse=reverse)


@app.post("/api/tasks", status_code=201)
def create_task(payload: TaskCreate):
    try:
        task_id = task_service.add_new_task(
            title=payload.title,
            description=payload.description,
            priority=payload.priority,
            status=payload.status,
            category=payload.category,
            due_date_str=payload.due_date,
            completed_date_str=payload.completed_date,
            tags=payload.tags,
            notes=payload.notes,
        )
        return task_service.get_task_by_id(task_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.patch("/api/tasks/{task_id}")
def update_task(task_id: int, payload: TaskUpdate):
    if not task_service.get_task_by_id(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    try:
        task_service.modify_task_field(task_id, payload.choice_number, payload.new_value)
        return task_service.get_task_by_id(task_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/tasks/{task_id}/complete")
def complete_task(task_id: int):
    if not task_service.get_task_by_id(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    task_service.mark_task_as_completed(task_id)
    return task_service.get_task_by_id(task_id)


@app.delete("/api/tasks/{task_id}")
def delete_task(task_id: int):
    if not task_service.remove_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return {"deleted": True, "id": task_id}


@app.get("/api/reminders")
def get_reminders():
    return notification_service.get_deadline_reminders()


@app.get("/api/dashboard")
def get_dashboard_metrics():
    tasks = task_service.get_all_tasks()
    total = len(tasks)
    completed = sum(1 for t in tasks if t.get("status") == "Completed")
    return {
        "total": total,
        "completed": completed,
        "pending": sum(1 for t in tasks if t.get("status") == "Pending"),
        "in_progress": sum(1 for t in tasks if t.get("status") == "In Progress"),
        "overdue": sum(1 for t in tasks if is_overdue(t.get("due_date"), t.get("status", ""))),
        "due_today": sum(1 for t in tasks if is_due_today(t.get("due_date"), t.get("status", ""))),
        "due_week": sum(1 for t in tasks if is_upcoming(t.get("due_date"), t.get("status", ""), 7)),
        "completion_rate": round((completed / total) * 100, 1) if total else 0.0,
    }


# Serve frontend
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def serve_home():
    return FileResponse("static/index.html")