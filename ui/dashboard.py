from services.task_service import get_all_tasks
from utils.date_utils import is_overdue, is_due_today, is_upcoming


def show_dashboard():
    """Calculates and prints task statistics and productivity metrics."""
    tasks = get_all_tasks()
    total = len(tasks)

    if total == 0:
        print("\n====== PyTask Dashboard ======")
        print("No tasks available yet. Create some tasks to see statistics!")
        print("==============================")
        return

    # Status counts
    pending = sum(1 for t in tasks if t.get("status") == "Pending")
    upcoming_status = sum(1 for t in tasks if t.get("status") == "Upcoming")
    in_progress = sum(1 for t in tasks if t.get("status") == "In Progress")
    completed = sum(1 for t in tasks if t.get("status") == "Completed")

    # Deadline counts
    overdue = sum(1 for t in tasks if is_overdue(t.get("due_date"), t.get("status", "")))
    due_today = sum(1 for t in tasks if is_due_today(t.get("due_date"), t.get("status", "")))
    due_week = sum(1 for t in tasks if is_upcoming(t.get("due_date"), t.get("status", ""), days_ahead=7))

    # Priority counts
    critical = sum(1 for t in tasks if t.get("priority") == "Critical")
    high = sum(1 for t in tasks if t.get("priority") == "High")
    medium = sum(1 for t in tasks if t.get("priority") == "Medium")
    low = sum(1 for t in tasks if t.get("priority") == "Low")

    # Completion percentage
    completion_rate = (completed / total) * 100

    print("\n================ PyTask Dashboard ================")
    print(f"Total Tasks       : {total}")
    print(f"Completion Rate   : {completion_rate:.1f}% ({completed}/{total} completed)")
    print("--------------------------------------------------")
    print("Status Breakdown:")
    print(f"  - Pending       : {pending}")
    print(f"  - Upcoming      : {upcoming_status}")
    print(f"  - In Progress   : {in_progress}")
    print(f"  - Completed     : {completed}")
    print("--------------------------------------------------")
    print("Deadline Overview:")
    print(f"  - Overdue       : {overdue}")
    print(f"  - Due Today     : {due_today}")
    print(f"  - Due This Week : {due_week}")
    print("--------------------------------------------------")
    print("Priority Breakdown:")
    print(f"  - Critical      : {critical}")
    print(f"  - High          : {high}")
    print(f"  - Medium        : {medium}")
    print(f"  - Low           : {low}")
    print("==================================================")