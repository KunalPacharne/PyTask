from utils.date_utils import is_valid_date

VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]
VALID_STATUSES = ["Pending", "Upcoming", "In Progress", "Completed"]


def is_valid_title(title: str, max_length: int = 100) -> bool:
    """Checks that the title is non-empty and within a sensible length."""
    cleaned = title.strip()
    return 0 < len(cleaned) <= max_length


def is_valid_priority(priority: str) -> bool:
    return priority in VALID_PRIORITIES


def is_valid_status(status: str) -> bool:
    return status in VALID_STATUSES


def is_valid_task_id(raw_id: str) -> bool:
    """Checks if the input can be converted into a positive integer ID."""
    return raw_id.strip().isdigit() and int(raw_id.strip()) > 0


def prompt_valid_title() -> str:
    while True:
        title = input("Enter title: ").strip()
        if is_valid_title(title):
            return title
        print("Title cannot be empty and must be under 100 characters.")


def prompt_valid_priority() -> str:
    while True:
        priority = input("Enter priority (Low/Medium/High/Critical): ").strip()
        if is_valid_priority(priority):
            return priority
        print("Invalid priority! Choose Low, Medium, High, or Critical.")


def prompt_valid_status() -> str:
    while True:
        status = input("Enter status (Pending/Upcoming/In Progress/Completed): ").strip()
        if is_valid_status(status):
            return status
        print("Invalid status! Choose Pending, Upcoming, In Progress, or Completed.")


def prompt_valid_date(prompt_text: str, allow_empty: bool = False) -> str:
    while True:
        raw_date = input(prompt_text).strip()
        if allow_empty and not raw_date:
            return ""
        if is_valid_date(raw_date):
            return raw_date
        print("Invalid format! Please use YYYY-MM-DD (e.g., 2026-12-15).")