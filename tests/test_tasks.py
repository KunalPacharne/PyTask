from datetime import date, timedelta
import pytest
from database import database
from services import task_service, search_service, notification_service
from utils import date_utils


@pytest.fixture
def temp_db(tmp_path, monkeypatch):
    test_db_path = str(tmp_path / "test_services.db")
    monkeypatch.setattr(database, "DB_NAME", test_db_path)
    database.init_db()
    return test_db_path


def test_create_and_empty_title_validation(temp_db):
    with pytest.raises(ValueError):
        task_service.add_new_task("   ", "", "Medium", "Pending", "Work", "", None, "", "")

    tid = task_service.add_new_task(
        title="Build PyTask",
        description="Complete Phase 5",
        priority="Critical",
        status="Pending",
        category="Programming",
        due_date_str="2026-12-15",
        completed_date_str=None,
        tags="python,cli",
        notes=""
    )
    task = task_service.get_task_by_id(tid)
    assert task["title"] == "Build PyTask"
    assert task["status"] == "Pending"


def test_search_filter_and_sort(temp_db):
    task_service.add_new_task("Python API", "Build FastAPI", "High", "Pending", "Programming", "2026-12-12", None, "python", "")
    task_service.add_new_task("Math Revision", "Calculus", "Critical", "Pending", "Study", "2026-12-08", None, "exam", "")
    task_service.add_new_task("Buy Groceries", "Milk and eggs", "Low", "Completed", "Personal", "2026-12-05", "2026-12-05", "home", "")

    # Search
    results = search_service.search_tasks("python")
    assert len(results) == 1
    assert results[0]["title"] == "Python API"

    # Combined Filter
    filtered = search_service.filter_tasks(status="Pending", priority="Critical")
    assert len(filtered) == 1
    assert filtered[0]["title"] == "Math Revision"

    # Sort by Priority (Critical -> High -> Low)
    all_tasks = task_service.get_all_tasks()
    sorted_tasks = search_service.sort_tasks(all_tasks, sort_by="priority")
    assert [t["priority"] for t in sorted_tasks] == ["Critical", "High", "Low"]


def test_date_utilities_and_reminders(temp_db):
    today = date.today()
    yesterday_str = str(today - timedelta(days=1))
    today_str = str(today)
    tomorrow_str = str(today + timedelta(days=1))

    assert date_utils.is_overdue(yesterday_str, "Pending") is True
    assert date_utils.is_overdue(yesterday_str, "Completed") is False
    assert date_utils.is_due_today(today_str, "Pending") is True
    assert date_utils.is_upcoming(tomorrow_str, "Pending", days_ahead=7) is True

    task_service.add_new_task("Late Task", "", "High", "Pending", "Work", yesterday_str, None, "", "")
    task_service.add_new_task("Today Task", "", "Medium", "Pending", "Work", today_str, None, "", "")
    task_service.add_new_task("Soon Task", "", "Low", "Pending", "Work", tomorrow_str, None, "", "")

    alerts = notification_service.get_deadline_reminders()
    assert len(alerts["overdue"]) == 1
    assert len(alerts["due_today"]) == 1
    assert len(alerts["due_soon"]) == 1