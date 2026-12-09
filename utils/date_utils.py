from datetime import datetime, date, timedelta
from typing import Optional


def parse_date(date_str: Optional[str]) -> Optional[date]:
    """Converts a 'YYYY-MM-DD' string into a Python date object."""
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def is_valid_date(date_str: str) -> bool:
    """Checks if a string matches the YYYY-MM-DD format."""
    return parse_date(date_str) is not None


def is_overdue(due_date_str: Optional[str], status: str) -> bool:
    """True if the task is not completed and its due date is before today."""
    if status == "Completed":
        return False
    due = parse_date(due_date_str)
    if not due:
        return False
    return due < date.today()


def is_due_today(due_date_str: Optional[str], status: str) -> bool:
    """True if the task is not completed and its due date is today."""
    if status == "Completed":
        return False
    due = parse_date(due_date_str)
    if not due:
        return False
    return due == date.today()


def is_upcoming(due_date_str: Optional[str], status: str, days_ahead: int = 7) -> bool:
    """True if the task is not completed and due between tomorrow and N days ahead."""
    if status == "Completed":
        return False
    due = parse_date(due_date_str)
    if not due:
        return False
    today = date.today()
    return today < due <= (today + timedelta(days=days_ahead))