from typing import Dict, List, Any
from services.task_service import get_all_tasks
from utils.date_utils import is_overdue, is_due_today, is_upcoming


def get_overdue_tasks() -> List[Dict[str, Any]]:
    tasks = get_all_tasks()
    return [t for t in tasks if is_overdue(t.get("due_date"), t.get("status", ""))]


def get_todays_tasks() -> List[Dict[str, Any]]:
    tasks = get_all_tasks()
    return [t for t in tasks if is_due_today(t.get("due_date"), t.get("status", ""))]


def get_upcoming_tasks(days: int = 7) -> List[Dict[str, Any]]:
    tasks = get_all_tasks()
    return [t for t in tasks if is_upcoming(t.get("due_date"), t.get("status", ""), days)]


def get_deadline_reminders() -> Dict[str, List[Dict[str, Any]]]:
    """Collects urgent deadline alerts into one summary dictionary."""
    return {
        "overdue": get_overdue_tasks(),
        "due_today": get_todays_tasks(),
        "due_soon": get_upcoming_tasks(days=3),
    }