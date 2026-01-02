"""
CLI Handlers - Action handlers for menu options.

This module provides handler functions for each menu action:
add, view, update, delete, and toggle task completion.
"""

from src.services.task_service import TaskService
from src.cli.validators import parse_int


def handle_add_task(service: TaskService) -> None:
    """
    Handle the Add Task action.

    Prompts for title (required) and description (optional),
    validates input, and creates the task.

    Args:
        service: The TaskService instance
    """
    print()

    # Get title (required)
    title = input("Enter task title: ")

    # Get description (optional)
    description = input("Enter task description (press Enter to skip): ")

    try:
        task = service.add_task(title, description)
        print(f"Task {task.id} added: {task.title}")
    except ValueError as e:
        print(str(e))


def handle_view_tasks(service: TaskService) -> None:
    """
    Handle the View Tasks action.

    Displays all tasks in a formatted list with ID, status, and title.
    Shows "No tasks yet." if the list is empty.

    Args:
        service: The TaskService instance
    """
    print()
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks yet.")
        return

    print("=" * 50)
    print("                YOUR TASKS")
    print("=" * 50)
    print(f"{'ID':<5} | {'Status':<8} | {'Title'}")
    print("-" * 5 + "-+-" + "-" * 8 + "-+-" + "-" * 30)

    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        # Truncate title if too long for display
        display_title = task.title[:30] + "..." if len(task.title) > 30 else task.title
        print(f"{task.id:<5} | {status:<8} | {display_title}")

        # Show description if present (truncated)
        if task.description:
            desc_preview = (
                task.description[:40] + "..."
                if len(task.description) > 40
                else task.description
            )
            print(f"{'':>5}   {'':>8}   > {desc_preview}")

    print("=" * 50)


def handle_update_task(service: TaskService) -> None:
    """
    Handle the Update Task action.

    Prompts for task ID, then new title and description.
    Keeps original values if user presses Enter without input.

    Args:
        service: The TaskService instance
    """
    print()

    # Get task ID
    id_input = input("Enter task ID to update: ")
    task_id = parse_int(id_input)

    if task_id is None:
        print("Please enter a valid number.")
        return

    # Check if task exists
    task = service.get_task(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    # Get new title (empty keeps current)
    print(f"Current title: {task.title}")
    new_title = input("Enter new title (press Enter to keep current): ")

    # Get new description (empty keeps current)
    print(f"Current description: {task.description or '(empty)'}")
    new_description = input("Enter new description (press Enter to keep current): ")

    # Determine what to update
    title_to_update = new_title.strip() if new_title.strip() else None
    desc_to_update = new_description if new_description else None

    # If user entered empty string for description, keep current
    # If user entered whitespace only, treat as wanting to keep current
    if new_description == "":
        desc_to_update = None

    try:
        result = service.update_task(task_id, title_to_update, desc_to_update)
        if result:
            print(f"Task {task_id} updated.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(str(e))


def handle_delete_task(service: TaskService) -> None:
    """
    Handle the Delete Task action.

    Prompts for task ID and confirmation before deletion.

    Args:
        service: The TaskService instance
    """
    print()

    # Get task ID
    id_input = input("Enter task ID to delete: ")
    task_id = parse_int(id_input)

    if task_id is None:
        print("Please enter a valid number.")
        return

    # Check if task exists
    task = service.get_task(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    # Confirm deletion
    confirm = input(f"Delete task {task_id} '{task.title}'? (y/n): ")

    if confirm.lower() == "y":
        service.delete_task(task_id)
        print(f"Task {task_id} deleted.")
    else:
        print("Deletion cancelled.")


def handle_toggle_task(service: TaskService) -> None:
    """
    Handle the Toggle Complete/Incomplete action.

    Prompts for task ID and toggles its completion status.

    Args:
        service: The TaskService instance
    """
    print()

    # Get task ID
    id_input = input("Enter task ID to toggle: ")
    task_id = parse_int(id_input)

    if task_id is None:
        print("Please enter a valid number.")
        return

    # Toggle the task
    task = service.toggle_task(task_id)

    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    if task.completed:
        print(f"Task {task_id} marked as complete.")
    else:
        print(f"Task {task_id} marked as incomplete.")
