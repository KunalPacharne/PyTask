from services.task_service import (
    add_new_task,
    get_all_tasks,
    get_task_by_id,
    modify_task_field,
    mark_task_as_completed,
    remove_task,
)
from services.search_service import (
    search_tasks,
    filter_tasks,
    sort_tasks,
)
from services.notification_service import (
    get_overdue_tasks,
    get_todays_tasks,
    get_upcoming_tasks,
    get_deadline_reminders,
)
from ui.task_view import display_task_summary_list, display_task_details
from ui.dashboard import show_dashboard
from utils.validators import (
    is_valid_priority,
    is_valid_status,
    is_valid_title,
    prompt_valid_title,
    prompt_valid_priority,
    prompt_valid_status,
    prompt_valid_date,
)


def create_task_ui():
    title = prompt_valid_title()
    description = input("Enter description: ").strip()
    priority = prompt_valid_priority()
    status = prompt_valid_status()
    category = input("Enter Category (e.g., Work, Study, Programming): ").strip() or "General"
    due_date_raw = prompt_valid_date(
        "Enter due date (YYYY-MM-DD) or press Enter to skip: ", allow_empty=True
    )

    completed_date_raw = None
    if status == "Completed":
        completed_date_raw = prompt_valid_date("Enter Completion date (YYYY-MM-DD): ")

    tags = input("Enter tags (comma-separated): ").strip()
    notes = input("Enter notes: ").strip()

    task_id = add_new_task(
        title=title,
        description=description,
        priority=priority,
        status=status,
        category=category,
        due_date_str=due_date_raw,
        completed_date_str=completed_date_raw,
        tags=tags,
        notes=notes,
    )
    print(f"\nTask created successfully with ID: {task_id}")


def view_tasks_menu_ui():
    view_menu = (
        "\n--- View Tasks ---\n"
        "1. All Tasks\n"
        "2. Pending Tasks\n"
        "3. In Progress Tasks\n"
        "4. Completed Tasks\n"
        "5. Today's Tasks\n"
        "6. Upcoming Tasks (Next 7 Days)\n"
        "7. Overdue Tasks\n"
    )
    print(view_menu)
    try:
        choice = int(input("Select view (1-7): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if choice == 1:
        display_task_summary_list(get_all_tasks(), "All Tasks")
    elif choice == 2:
        display_task_summary_list(filter_tasks(status="Pending"), "Pending Tasks")
    elif choice == 3:
        display_task_summary_list(filter_tasks(status="In Progress"), "In Progress Tasks")
    elif choice == 4:
        display_task_summary_list(filter_tasks(status="Completed"), "Completed Tasks")
    elif choice == 5:
        display_task_summary_list(get_todays_tasks(), "Today's Tasks")
    elif choice == 6:
        display_task_summary_list(get_upcoming_tasks(days=7), "Upcoming Tasks (Next 7 Days)")
    elif choice == 7:
        display_task_summary_list(get_overdue_tasks(), "Overdue Tasks")
    else:
        print("Invalid selection.")


def view_single_task_ui():
    try:
        task_id = int(input("Enter the TASK ID to view: "))
        t = get_task_by_id(task_id)
        if t:
            display_task_details(t)
        else:
            print(f"No task found with ID {task_id}.")
    except ValueError:
        print("Please enter a valid numeric Task ID.")


def reminders_ui():
    alerts = get_deadline_reminders()
    print("\n====== Deadline Reminders ======")
    display_task_summary_list(alerts["overdue"], "OVERDUE")
    display_task_summary_list(alerts["due_today"], "DUE TODAY")
    display_task_summary_list(alerts["due_soon"], "DUE SOON (Next 3 Days)")
    print("================================")


def search_tasks_ui():
    keyword = input("Enter search keyword (ID, title, description, category, or tag): ")
    results = search_tasks(keyword)
    display_task_summary_list(results, f"Search Results for '{keyword}'")


def filter_tasks_ui():
    print("\n--- Filter Tasks (Press Enter to skip any filter) ---")
    status = input("Filter by Status (Pending/Upcoming/In Progress/Completed): ").strip() or None
    priority = input("Filter by Priority (Low/Medium/High/Critical): ").strip() or None
    category = input("Filter by Category: ").strip() or None
    tag = input("Filter by Tag: ").strip() or None
    due_date = input("Filter by Due Date (YYYY-MM-DD): ").strip() or None
    created_date = input("Filter by Creation Date (YYYY-MM-DD): ").strip() or None

    results = filter_tasks(
        status=status,
        priority=priority,
        category=category,
        tag=tag,
        due_date=due_date,
        created_date=created_date,
    )
    display_task_summary_list(results, "Filtered Tasks")


def sort_tasks_ui():
    sort_menu = (
        "\n--- Sort Tasks By ---\n"
        "1. Priority (Critical -> Low)\n"
        "2. Due Date\n"
        "3. Creation Date\n"
        "4. Completion Date\n"
        "5. Title\n"
        "6. Status\n"
        "7. Category\n"
    )
    print(sort_menu)
    sort_fields = {
        1: "priority",
        2: "due_date",
        3: "created_at",
        4: "completed_at",
        5: "title",
        6: "status",
        7: "category",
    }

    try:
        choice = int(input("Select sort option (1-7): "))
        if choice not in sort_fields:
            print("Invalid choice.")
            return

        order = input("Sort descending / reverse? (y/n): ").strip().lower()
        reverse = order == "y"

        tasks = get_all_tasks()
        sorted_list = sort_tasks(tasks, sort_by=sort_fields[choice], reverse=reverse)
        display_task_summary_list(sorted_list, f"Tasks Sorted by {sort_fields[choice]}")
    except ValueError:
        print("Please enter a valid number.")


def update_task_ui():
    try:
        task_id = int(input("Enter the TASK ID to update: "))
        t = get_task_by_id(task_id)
        if not t:
            print(f"No task found with ID {task_id}.")
            return

        update_menu = (
            "\n--- Select Field to Update ---\n"
            "1. Update Title\n"
            "2. Update Description\n"
            "3. Update Priority\n"
            "4. Update Status\n"
            "5. Update Category\n"
            "6. Update Due Date\n"
            "7. Update Completion Date\n"
            "8. Update Tags\n"
            "9. Update Notes\n"
        )
        print(update_menu)
        choice_update = int(input("Enter your choice (1-9): "))

        if choice_update == 1:
            new_info = prompt_valid_title()
        elif choice_update == 3:
            new_info = prompt_valid_priority()
        elif choice_update == 4:
            new_info = prompt_valid_status()
        elif choice_update in (6, 7):
            new_info = prompt_valid_date("Enter new date (YYYY-MM-DD): ")
        else:
            new_info = input("Enter new value: ").strip()

        if modify_task_field(task_id, choice_update, new_info):
            print("Task updated successfully!")
            updated_task = get_task_by_id(task_id)
            display_task_details(updated_task)
        else:
            print("Failed to update task.")
    except ValueError as e:
        print(f"Error: {e}")


def complete_task_ui():
    try:
        task_id = int(input("Enter the TASK ID to mark as completed: "))
        t = get_task_by_id(task_id)
        if not t:
            print(f"No task found with ID {task_id}.")
            return

        comp_date = prompt_valid_date(
            "Enter completion date (YYYY-MM-DD) or press Enter for today: ",
            allow_empty=True,
        )
        comp_date = comp_date if comp_date else None

        if mark_task_as_completed(task_id, comp_date):
            print("Task marked as Completed!")
            updated_task = get_task_by_id(task_id)
            display_task_details(updated_task)
        else:
            print("Failed to update task status.")
    except ValueError:
        print("Please enter a valid numeric Task ID.")


def delete_task_ui():
    try:
        task_id = int(input("Enter the TASK ID to delete: "))
        t = get_task_by_id(task_id)
        if not t:
            print(f"No task found with ID {task_id}.")
            return

        display_task_details(t)
        confirm = input("Type 'yes' to permanently delete this task: ").lower()
        if confirm == "yes":
            remove_task(task_id)
            print("Task deleted successfully!")
        else:
            print("Task deletion aborted.")
    except ValueError:
        print("Please enter a valid numeric Task ID.")


def run_cli():
    """Main interactive CLI loop."""
    reminders_ui()

    main_menu = (
        "\n====== PyTask CLI ======\n"
        "1. Create Task\n"
        "2. View Tasks (Status / Today / Upcoming / Overdue)\n"
        "3. View Single Task\n"
        "4. Search Tasks\n"
        "5. Filter Tasks\n"
        "6. Sort Tasks\n"
        "7. Update Task\n"
        "8. Complete Task\n"
        "9. Delete Task\n"
        "10. Deadline Reminders\n"
        "11. Dashboard\n"
        "12. Exit\n"
        "========================="
    )

    while True:
        print(main_menu)
        try:
            choice = int(input("Enter Choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            create_task_ui()
        elif choice == 2:
            view_tasks_menu_ui()
        elif choice == 3:
            view_single_task_ui()
        elif choice == 4:
            search_tasks_ui()
        elif choice == 5:
            filter_tasks_ui()
        elif choice == 6:
            sort_tasks_ui()
        elif choice == 7:
            update_task_ui()
        elif choice == 8:
            complete_task_ui()
        elif choice == 9:
            delete_task_ui()
        elif choice == 10:
            reminders_ui()
        elif choice == 11:
            show_dashboard()
        elif choice == 12:
            print("Exiting PyTask. Good luck with your productivity!")
            break
        else:
            print("Invalid choice, please select between 1 and 12.")