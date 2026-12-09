import os

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database settings
DB_NAME = os.path.join(BASE_DIR, "pytask.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")

# Task field defaults & options
VALID_PRIORITIES = ["Low", "Medium", "High", "Critical"]
VALID_STATUSES = ["Pending", "Upcoming", "In Progress", "Completed"]
DEFAULT_CATEGORIES = [
    "Work",
    "Personal",
    "Study",
    "Robotics",
    "Programming",
    "Projects",
    "Miscellaneous",
]

# Deadline reminder windows (in days)
UPCOMING_DAYS_WINDOW = 7
DUE_SOON_DAYS_WINDOW = 3
DATE_FORMAT = "%Y-%m-%d"