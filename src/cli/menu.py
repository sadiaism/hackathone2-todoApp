"""CLI menu for the Todo application."""

from typing import Optional
from src.models.task import Task
from src.services.todo_service import TodoService


def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Todo App ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print()


def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        The validated menu choice (1-6)
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            print("Invalid choice. Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid choice. Please enter a number between 1 and 6.")


def get_task_id_input() -> Optional[int]:
    """Get and validate task ID input from user.

    Returns:
        The validated task ID, or None if input fails
    """
    try:
        task_id = int(input("Enter task ID: "))
        return task_id
    except ValueError:
        print("Please enter a valid number.")
        return None


def handle_add_task(service: TodoService) -> None:
    """Handle adding a new task.

    Args:
        service: The TodoService instance
    """
    # Get title with validation
    while True:
        title = input("Enter task title: ").strip()
        if title:
            break
        print("Task title cannot be empty.")

    # Get description with validation
    while True:
        description = input("Enter task description: ").strip()
        if description:
            break
        print("Task description cannot be empty.")

    # Add the task
    task = service.add_task(title, description)
    print(f"Task added successfully! (ID: {task.id})")


def format_task_display(task: Task) -> str:
    """Format a single task for display.

    Args:
        task: The task to format

    Returns:
        Formatted string representation
    """
    return f"{task.id} | {task.status:<10} | {task.title} | {task.description}"


def display_tasks(tasks: list) -> None:
    """Display all tasks in a formatted table.

    Args:
        tasks: List of tasks to display
    """
    print("\n=== Tasks ===")
    print("ID | Status    | Title         | Description")
    print("---|-----------|---------------|-------------")
    for task in tasks:
        print(f"{task.id:<2} | {task.status:<10} | {task.title} | {task.description}")


def handle_view_tasks(service: TodoService) -> None:
    """Handle viewing all tasks.

    Args:
        service: The TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        print("\n=== Tasks ===")
        print("No tasks found. Add a task to get started!")
    else:
        display_tasks(tasks)


def handle_update_task(service: TodoService) -> None:
    """Handle updating an existing task.

    Args:
        service: The TodoService instance
    """
    task_id = get_task_id_input()
    if task_id is None:
        return

    task = service.get_task(task_id)
    if task is None:
        print("Task not found.")
        return

    # Get new title (or keep current)
    new_title = input("Enter new title (or press Enter to keep current): ").strip()
    if not new_title:
        new_title = None

    # Get new description (or keep current)
    new_desc = input("Enter new description (or press Enter to keep current): ").strip()
    if not new_desc:
        new_desc = None

    updated = service.update_task(task_id, new_title, new_desc)
    if updated:
        print(f"Task {task_id} updated successfully!")
    else:
        print("Task not found.")


def handle_delete_task(service: TodoService) -> None:
    """Handle deleting a task.

    Args:
        service: The TodoService instance
    """
    task_id = get_task_id_input()
    if task_id is None:
        return

    if service.delete_task(task_id):
        print(f"Task {task_id} deleted successfully!")
    else:
        print("Task not found.")


def handle_toggle_status(service: TodoService) -> None:
    """Handle toggling task status.

    Args:
        service: The TodoService instance
    """
    task_id = get_task_id_input()
    if task_id is None:
        return

    task = service.toggle_status(task_id)
    if task is None:
        print("Task not found.")
    elif task.status == Task.COMPLETED:
        print(f"Task {task_id} marked as Completed!")
    else:
        print(f"Task {task_id} marked as Pending!")


def handle_main_menu(service: TodoService) -> None:
    """Run the main menu loop.

    Args:
        service: The TodoService instance
    """
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == 1:
            handle_add_task(service)
        elif choice == 2:
            handle_view_tasks(service)
        elif choice == 3:
            handle_update_task(service)
        elif choice == 4:
            handle_delete_task(service)
        elif choice == 5:
            handle_toggle_status(service)
        elif choice == 6:
            print("Goodbye!")
            break


def handle_exit() -> None:
    """Handle application exit."""
    print("Goodbye!")
