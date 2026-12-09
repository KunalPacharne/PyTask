# PyTask — Modular CLI Task Manager

PyTask is a modular, persistent command-line task management application built with Python and SQLite. It manages tasks across their full lifecycle—creation, organization, search, filtering, deadline tracking, completion, and productivity analytics.

## Features
- **Full CRUD Lifecycle:** Create, view, update, complete, and safely delete tasks with confirmation.
- **SQLite Persistence:** Automatic schema initialization and local storage using Python's built-in `sqlite3`.
- **Search, Filter & Sort:** Keyword search across ID, title, description, category, and tags; multi-criteria filtering; and priority/date sorting.
- **Deadline Tracking & Reminders:** Automatic overdue detection, Today's Tasks, Upcoming Tasks (7-day window), and startup deadline alerts.
- **Productivity Dashboard:** Real-time completion percentage along with status, deadline, and priority breakdowns.

## Project Architecture
```text
PyTask/
├── main.py                  # Application entry point
├── config/
│   └── config.py            # Centralized configuration and constants
├── models/
│   └── task.py              # Task dataclass model
├── database/
│   ├── database.py          # SQLite connection and CRUD queries
│   └── schema.sql           # Database table schema
├── services/
│   ├── task_service.py      # Core task business logic
│   ├── search_service.py    # Search, filtering, and sorting logic
│   └── notification_service.py # Deadline reminder grouping
├── ui/
│   ├── menu.py              # Interactive CLI menus and workflows
│   ├── task_view.py         # Formatted task display helpers
│   └── dashboard.py         # Analytics and metrics display
├── utils/
│   ├── date_utils.py        # Date parsing and deadline comparisons
│   └── validators.py        # Input validation helpers
├── tests/
│   ├── test_database.py     # Database persistence unit tests
│   └── test_tasks.py        # Service, search, and date unit tests
├── requirements.txt
└── README.md