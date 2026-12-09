def display_task_summary_list(tasks: list, heading: str = "Tasks"):
    """Prints a compact list of tasks for View, Search, Filter, and Sort."""
    if not tasks:
        print(f"\nNo matching tasks found for {heading}.")
        return

    print(f"\n--- {heading} ({len(tasks)}) ---")
    for t in tasks:
        print(
            f"ID: {t['id']} | [{t['priority']}] {t['title']} "
            f"| Status: {t['status']} | Category: {t['category']} | Due: {t['due_date']}"
        )


def display_task_details(t: dict):
    """Prints full details for a single task."""
    print(f"\n--- Task Details (ID: {t['id']}) ---")
    print(f"Title           : {t['title']}")
    print(f"Description     : {t['description']}")
    print(f"Priority        : {t['priority']}")
    print(f"Status          : {t['status']}")
    print(f"Category        : {t['category']}")
    print(f"Created At      : {t['created_at']}")
    print(f"Due Date        : {t['due_date']}")
    print(f"Completion Date : {t['completed_at']}")
    print(f"Tags            : {t['tags']}")
    print(f"Notes           : {t['notes']}")
    print("-----------------------------------")