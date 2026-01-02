"""
Todo Application - Main Entry Point

Phase I: In-Memory Python Console Todo Application

This is the entry point for the Todo application. It initializes the
storage and service layers, then runs the main menu loop.

Usage:
    python -m src.main
"""

from src.storage.memory_store import MemoryStore
from src.services.task_service import TaskService
from src.cli.menu import main_loop, display_welcome, display_goodbye


def main() -> None:
    """
    Main function - Application entry point.

    Initializes services and runs the main application loop.
    """
    # Initialize storage and service
    store = MemoryStore()
    service = TaskService(store)

    # Display welcome message
    display_welcome()

    # Run main loop
    main_loop(service)

    # Display goodbye message
    display_goodbye()


if __name__ == "__main__":
    main()
