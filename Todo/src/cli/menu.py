"""
CLI Menu - Menu display and main application loop.

This module provides the menu interface and main loop that
dispatches user choices to the appropriate handlers.
"""

from src.services.task_service import TaskService
from src.cli.handlers import (
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_delete_task,
    handle_toggle_task,
)


def display_welcome() -> None:
    """Display the welcome message when application starts."""
    print()
    print("=" * 50)
    print("         TODO APPLICATION - Phase I")
    print("=" * 50)
    print("Welcome! Manage your tasks with this simple app.")
    print()


def display_goodbye() -> None:
    """Display the goodbye message when application exits."""
    print()
    print("Goodbye!")
    print()


def display_menu() -> None:
    """Display the main menu options."""
    print()
    print("-" * 30)
    print("           MAIN MENU")
    print("-" * 30)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Complete/Incomplete")
    print("0. Exit")
    print("-" * 30)


def main_loop(service: TaskService) -> None:
    """
    Run the main application loop.

    Displays menu, accepts user input, and dispatches to handlers.
    Continues until user selects Exit (0).

    Args:
        service: The TaskService instance for task operations
    """
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            handle_add_task(service)
        elif choice == "2":
            handle_view_tasks(service)
        elif choice == "3":
            handle_update_task(service)
        elif choice == "4":
            handle_delete_task(service)
        elif choice == "5":
            handle_toggle_task(service)
        else:
            print()
            print("Invalid choice. Please enter a number from the menu.")
