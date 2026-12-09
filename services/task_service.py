from datetime import datetime, date
from typing import Optional, List, Dict, Any
from database.database import (
    insert_task,
    fetch_all_tasks,
    fetch_task_by_id,
    update_task_field,
    complete_task_db,
    delete_task_by_id
)

def add_new_task(
    title: str,
    description: str,
    priority: str,
    status: str,
    category: str,
    due_date_str: str,
    completed_date_str: Optional[str],
    tags: str,
    notes: str
) -> int:
    """Validates task data and calls database layer to insert a new task."""
    if not title.strip():
        raise ValueError("Title cannot be empty.")
    
    created_at = datetime.now().isoformat()
    
    task_id = insert_task(
        title=title,
        description=description,
        priority=priority,
        status=status,
        category=category,
        created_at=created_at,
        due_date=due_date_str,
        completed_at=completed_date_str,
        tags=tags,
        notes=notes
    )
    return task_id


def get_all_tasks() -> List[Dict[str, Any]]:
    """Fetches all tasks from the database and converts rows to dictionaries."""
    rows = fetch_all_tasks()
    return [dict(row) for row in rows]


def get_task_by_id(task_id: int) -> Optional[Dict[str, Any]]:
    """Fetches a single task by ID as a dictionary."""
    row = fetch_task_by_id(task_id)
    return dict(row) if row else None


def modify_task_field(task_id: int, choice_number: int, new_value: str) -> bool:
    """Maps the user's menu choice number to the correct database column and updates it."""
    field_mapping = {
        1: "title",
        2: "description",
        3: "priority",
        4: "status",
        5: "category",
        6: "due_date",
        7: "completed_at",
        8: "tags",
        9: "notes"
    }
    
    if choice_number not in field_mapping:
        raise ValueError("Invalid field selection.")
        
    field_name = field_mapping[choice_number]
    return update_task_field(task_id, field_name, new_value)


def mark_task_as_completed(task_id: int, completion_date_str: Optional[str] = None) -> bool:
    """Marks a task as completed with today's date if no date is provided."""
    if not completion_date_str:
        completion_date_str = str(date.today())
        
    return complete_task_db(task_id, completion_date_str, status="Completed")


def remove_task(task_id: int) -> bool:
    """Deletes a task by ID."""
    return delete_task_by_id(task_id)