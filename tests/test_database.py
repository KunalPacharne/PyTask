import pytest
from database import database


@pytest.fixture
def temp_db(tmp_path, monkeypatch):
    """Redirects DB_NAME to a temporary SQLite database for isolated testing."""
    test_db_path = str(tmp_path / "test_pytask.db")
    monkeypatch.setattr(database, "DB_NAME", test_db_path)
    database.init_db()
    return test_db_path


def test_insert_and_fetch_task(temp_db):
    task_id = database.insert_task(
        title="Write DB tests",
        description="Test SQLite insert and fetch",
        priority="High",
        status="Pending",
        category="Programming",
        created_at="2026-12-06T10:00:00",
        due_date="2026-12-10",
        completed_at=None,
        tags="python,testing",
        notes="Use pytest"
    )
    assert task_id == 1

    fetched = database.fetch_task_by_id(task_id)
    assert fetched is not None
    assert fetched["title"] == "Write DB tests"
    assert fetched["priority"] == "High"


def test_unique_ids_and_fetch_all(temp_db):
    id1 = database.insert_task("Task 1", "", "Low", "Pending", "Work", "2026-12-06", "", None, "", "")
    id2 = database.insert_task("Task 2", "", "Medium", "Pending", "Study", "2026-12-06", "", None, "", "")

    assert id1 != id2
    all_tasks = database.fetch_all_tasks()
    assert len(all_tasks) == 2


def test_update_and_complete_task(temp_db):
    task_id = database.insert_task("Initial Title", "", "Low", "Pending", "General", "2026-12-06", "2026-12-08", None, "", "")

    updated = database.update_task_field(task_id, "title", "Updated Title")
    assert updated is True
    assert database.fetch_task_by_id(task_id)["title"] == "Updated Title"

    completed = database.complete_task_db(task_id, "2026-12-09")
    assert completed is True
    row = database.fetch_task_by_id(task_id)
    assert row["status"] == "Completed"
    assert row["completed_at"] == "2026-12-09"
    assert row["due_date"] == "2026-12-08"  # Original due date stays intact


def test_delete_task(temp_db):
    task_id = database.insert_task("Temp Task", "", "Low", "Pending", "General", "2026-12-06", "", None, "", "")
    assert database.delete_task_by_id(task_id) is True
    assert database.fetch_task_by_id(task_id) is None
    assert database.delete_task_by_id(999) is False