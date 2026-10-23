import os
import sqlite3
from typing import List, Optional, Tuple

DB_NAME = "pytask.db"
SCHEMA_FILE = os.path.join(os.path.dirname(__file__), "schema.sql")


def get_connection() -> sqlite3.Connection:
    """Creates and returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Enables accessing columns by name
    return conn


def init_db():
    """Initializes the database using database/schema.sql."""
    if os.path.exists(SCHEMA_FILE):
        with open(SCHEMA_FILE, "r") as f:
            schema_script = f.read()

        with get_connection() as conn:
            conn.executescript(schema_script)
            conn.commit()
    else:
        print(f"Warning: Schema file not found at {SCHEMA_FILE}")


def insert_task(
    title: str,
    description: str,
    priority: str,
    status: str,
    category: str,
    created_at: str,
    due_date: str,
    completed_at: Optional[str],
    tags: str,
    notes: str,
) -> int:
    """Inserts a new task into SQLite and returns the assigned task ID."""
    query = """
        INSERT INTO tasks (title, description, priority, status, category, created_at, due_date, completed_at, tags, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            query,
            (
                title,
                description,
                priority,
                status,
                category,
                created_at,
                due_date,
                completed_at,
                tags,
                notes,
            ),
        )
        conn.commit()
        return cursor.lastrowid


def fetch_all_tasks() -> List[sqlite3.Row]:
    """Retrieves all tasks from the database."""
    query = "SELECT * FROM tasks"
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()


def fetch_task_by_id(task_id: int) -> Optional[sqlite3.Row]:
    """Retrieves a single task by its unique ID."""
    query = "SELECT * FROM tasks WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (task_id,))
        return cursor.fetchone()


def update_task_field(task_id: int, field_name: str, new_value: str) -> bool:
    """Dynamically updates a single field for a given task ID."""
    allowed_fields = [
        "title",
        "description",
        "priority",
        "status",
        "category",
        "due_date",
        "completed_at",
        "tags",
        "notes",
    ]

    if field_name not in allowed_fields:
        raise ValueError(f"Invalid field name: {field_name}")

    query = f"UPDATE tasks SET {field_name} = ? WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (new_value, task_id))
        conn.commit()
        return cursor.rowcount > 0


def complete_task_db(
    task_id: int, completion_date: str, status: str = "Completed"
) -> bool:
    """Marks a task as completed and records the completion timestamp."""
    query = "UPDATE tasks SET status = ?, completed_at = ? WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (status, completion_date, task_id))
        conn.commit()
        return cursor.rowcount > 0


def delete_task_by_id(task_id: int) -> bool:
    """Deletes a task by ID from the database."""
    query = "DELETE FROM tasks WHERE id = ?"
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (task_id,))
        conn.commit()
        return cursor.rowcount > 0