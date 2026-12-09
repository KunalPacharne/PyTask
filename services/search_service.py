from typing import List, Dict, Any, Optional
from services.task_service import get_all_tasks

PRIORITY_ORDER = {
    "Critical": 1,
    "High": 2,
    "Medium": 3,
    "Low": 4
}


def search_tasks(keyword: str) -> List[Dict[str, Any]]:
    """Searches tasks across ID, title, description, category, and tags."""
    keyword = keyword.strip().lower()
    if not keyword:
        return []

    tasks = get_all_tasks()
    results = []

    for task in tasks:
        # Match exact Task ID if keyword is numeric
        if keyword.isdigit() and task["id"] == int(keyword):
            results.append(task)
            continue

        # Match text fields (case-insensitive)
        searchable_text = " ".join([
            str(task.get("title") or ""),
            str(task.get("description") or ""),
            str(task.get("category") or ""),
            str(task.get("tags") or "")
        ]).lower()

        if keyword in searchable_text:
            results.append(task)

    return results


def filter_tasks(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    tag: Optional[str] = None,
    due_date: Optional[str] = None,
    created_date: Optional[str] = None
) -> List[Dict[str, Any]]:
    """Filters tasks using one or multiple optional criteria."""
    tasks = get_all_tasks()
    filtered = tasks

    if status:
        filtered = [t for t in filtered if (t.get("status") or "").lower() == status.lower()]

    if priority:
        filtered = [t for t in filtered if (t.get("priority") or "").lower() == priority.lower()]

    if category:
        filtered = [t for t in filtered if (t.get("category") or "").lower() == category.lower()]

    if tag:
        filtered = [t for t in filtered if tag.lower() in (t.get("tags") or "").lower()]

    if due_date:
        filtered = [t for t in filtered if (t.get("due_date") or "") == due_date]

    if created_date:
        # Matches YYYY-MM-DD prefix against ISO timestamp
        filtered = [t for t in filtered if (t.get("created_at") or "").startswith(created_date)]

    return filtered


def sort_tasks(
    tasks: List[Dict[str, Any]],
    sort_by: str = "due_date",
    reverse: bool = False
) -> List[Dict[str, Any]]:
    """Sorts a list of task dictionaries by the specified field."""
    if sort_by == "priority":
        return sorted(
            tasks,
            key=lambda t: PRIORITY_ORDER.get(t.get("priority"), 99),
            reverse=reverse
        )

    return sorted(
        tasks,
        key=lambda t: str(t.get(sort_by) or "zzzz").lower(),
        reverse=reverse
    )
