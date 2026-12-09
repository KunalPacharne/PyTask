from dataclasses import dataclass, asdict
from typing import Optional, Dict, Any


@dataclass
class Task:
    title: str
    description: str = ""
    priority: str = "Medium"
    status: str = "Pending"
    category: str = "General"
    due_date: Optional[str] = None
    tags: str = ""
    notes: str = ""
    id: Optional[int] = None
    created_at: Optional[str] = None
    completed_at: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Converts the Task object into a standard dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Creates a Task instance from a dictionary or sqlite3.Row."""
        return cls(
            id=data.get("id"),
            title=data.get("title", ""),
            description=data.get("description", ""),
            priority=data.get("priority", "Medium"),
            status=data.get("status", "Pending"),
            category=data.get("category", "General"),
            created_at=data.get("created_at"),
            due_date=data.get("due_date"),
            completed_at=data.get("completed_at"),
            tags=data.get("tags", ""),
            notes=data.get("notes", ""),
        )