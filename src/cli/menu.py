"""CLI menu for the Todo application with rich colorful interface."""

import sys
import os

# Force UTF-8 encoding on Windows
if sys.platform == "win32":
    os.environ["PYTHONIOENCODING"] = "utf-8"

from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich import box
from rich.style import Style
from rich.color import Color
from questionary import prompt, select, confirm, text
from prompt_toolkit.styles import Style as PromptStyle
from src.models.task import Task
from src.services.todo_service import TodoService

console = Console()


def display_welcome() -> None:
    """Display a colorful welcome message."""
    welcome_text = Text()
    welcome_text.append("Welcome to ", style="white")
    welcome_text.append("Todo App", style="bold #00ff00")
    welcome_text.append("!", style="white")

    console.print(Panel(
        welcome_text,
        title="[bold #ffff00]* Welcome *[/]",
        subtitle="[italic]Manage your tasks with style[/]",
        border_style="#00ff00",
        padding=(1, 2)
    ))


def display_menu() -> str:
    """Display interactive menu using questionary.

    Returns:
        The selected menu option
    """
    choices = [
        "[+] Add New Task",
        "[>] View All Tasks",
        "[*] Update Task",
        "[-] Delete Task",
        "[x] Mark Complete/Incomplete",
        "[<] Exit"
    ]

    answer = select(
        "What would you like to do?",
        choices=choices,
        style=PromptStyle([
            ('pointer', 'fg:#00ff00 bold'),
            ('highlighted', 'fg:#ffff00 bold'),
            ('selected', 'fg:#00ff00'),
        ])
    ).ask()
    return answer


def display_tasks_colorful(tasks: list) -> None:
    """Display all tasks in a colorful formatted table.

    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        console.print(Panel(
            Text("No tasks found. Add a task to get started!", justify="center"),
            title="[bold #ffff00]Tasks[/]",
            border_style="#ff6600",
            padding=(1, 2)
        ))
        return

    table = Table(
        title="[bold #ffff00]Your Tasks[/]",
        show_header=True,
        header_style="bold #00ffff",
        border_style="#00ff00",
        box=box.ROUNDED,
        expand=True
    )

    table.add_column("ID", justify="center", style="#ffff00", width=4)
    table.add_column("Status", justify="center", width=12)
    table.add_column("Title", style="#ffffff")
    table.add_column("Description", style="#cccccc")

    for task in tasks:
        if task.status == Task.COMPLETED:
            status_icon = "[OK]"
        else:
            status_icon = "[  ]"

        table.add_row(
            f"{task.id}",
            f"{status_icon} {task.status}",
            f"[bold]{task.title}[/]",
            task.description
        )

    console.print(Panel(
        table,
        border_style="#00ff00",
        padding=(1, 1)
    ))


def handle_add_task(service: TodoService) -> None:
    """Handle adding a new task with interactive prompts.

    Args:
        service: The TodoService instance
    """
    console.print(Panel(
        Text("+ Add New Task", style="bold #00ff00", justify="center"),
        border_style="#00ff00",
        padding=(1, 2)
    ))

    questions = [
        {
            'type': 'text',
            'name': 'title',
            'message': 'Enter task title:',
            'validate': lambda val: val.strip() != '' or 'Title cannot be empty!'
        },
        {
            'type': 'text',
            'name': 'description',
            'message': 'Enter task description:',
            'validate': lambda val: val.strip() != '' or 'Description cannot be empty!'
        }
    ]

    answers = prompt(questions)

    task = service.add_task(answers['title'], answers['description'])

    console.print(Panel(
        Text(f"[OK] Task added successfully!\n\n[bold]ID:[/] {task.id}\n[bold]Title:[/] {task.title}\n[bold]Description:[/] {task.description}", justify="center"),
        title="[bold #00ff00]Success[/]",
        border_style="#00ff00",
        padding=(1, 2)
    ))


def handle_view_tasks(service: TodoService) -> None:
    """Handle viewing all tasks.

    Args:
        service: The TodoService instance
    """
    tasks = service.get_all_tasks()
    display_tasks_colorful(tasks)


def handle_update_task(service: TodoService) -> None:
    """Handle updating an existing task.

    Args:
        service: The TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        console.print(Panel(
            Text("No tasks available to update.", justify="center", style="#ff6600"),
            title="[bold #ff6600]Warning[/]",
            border_style="#ff6600",
            padding=(1, 2)
        ))
        return

    # Create task list for selection
    task_choices = [
        f"ID {task.id}: {task.title}"
        for task in tasks
    ]

    console.print(Panel(
        Text("* Update Task", style="bold #ffff00", justify="center"),
        border_style="#ffff00",
        padding=(1, 2)
    ))

    selected = select("Select a task to update:", task_choices).ask()
    selected_idx = task_choices.index(selected)
    task = tasks[selected_idx]

    # Get updates
    questions = [
        {
            'type': 'text',
            'name': 'title',
            'message': 'Enter new title (or press Enter to keep current):',
            'default': task.title
        },
        {
            'type': 'text',
            'name': 'description',
            'message': 'Enter new description (or press Enter to keep current):',
            'default': task.description
        }
    ]

    answers = prompt(questions, style=PromptStyle([('default', '#888888')]))

    new_title = answers['title'].strip() if answers['title'].strip() else None
    new_desc = answers['description'].strip() if answers['description'].strip() else None

    updated = service.update_task(task.id, new_title, new_desc)
    if updated:
        console.print(Panel(
            Text(f"[OK] Task {task.id} updated successfully!", justify="center", style="#00ff00"),
            title="[bold #00ff00]Success[/]",
            border_style="#00ff00",
            padding=(1, 2)
        ))
    else:
        console.print(Panel(
            Text("Task not found.", justify="center", style="#ff0000"),
            title="[bold #ff0000]Error[/]",
            border_style="#ff0000",
            padding=(1, 2)
        ))


def handle_delete_task(service: TodoService) -> None:
    """Handle deleting a task.

    Args:
        service: The TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        console.print(Panel(
            Text("No tasks available to delete.", justify="center", style="#ff6600"),
            title="[bold #ff6600]Warning[/]",
            border_style="#ff6600",
            padding=(1, 2)
        ))
        return

    # Create task list for selection
    task_choices = [
        f"ID {task.id}: {task.title}"
        for task in tasks
    ]

    console.print(Panel(
        Text("- Delete Task", style="bold #ff0000", justify="center"),
        border_style="#ff0000",
        padding=(1, 2)
    ))

    selected = select("Select a task to delete:", task_choices).ask()
    selected_idx = task_choices.index(selected)
    task = tasks[selected_idx]

    # Confirm deletion
    if confirm(f"Are you sure you want to delete '{task.title}'?"):
        if service.delete_task(task.id):
            console.print(Panel(
                Text(f"[OK] Task {task.id} deleted successfully!", justify="center", style="#00ff00"),
                title="[bold #00ff00]Success[/]",
                border_style="#00ff00",
                padding=(1, 2)
            ))
        else:
            console.print(Panel(
                Text("Task not found.", justify="center", style="#ff0000"),
                title="[bold #ff0000]Error[/]",
                border_style="#ff0000",
                padding=(1, 2)
            ))
    else:
        console.print(Panel(
            Text("Deletion cancelled.", justify="center", style="#ffff00"),
            title="[bold #ffff00]Info[/]",
            border_style="#ffff00",
            padding=(1, 2)
        ))


def handle_toggle_status(service: TodoService) -> None:
    """Handle toggling task status.

    Args:
        service: The TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        console.print(Panel(
            Text("No tasks available.", justify="center", style="#ff6600"),
            title="[bold #ff6600]Warning[/]",
            border_style="#ff6600",
            padding=(1, 2)
        ))
        return

    # Create task list for selection
    task_choices = [
        f"ID {task.id}: {task.title} [{task.status}]"
        for task in tasks
    ]

    console.print(Panel(
        Text("[x] Toggle Status", style="bold #00ff00", justify="center"),
        border_style="#00ff00",
        padding=(1, 2)
    ))

    selected = select("Select a task to toggle status:", task_choices).ask()
    selected_idx = task_choices.index(selected)
    task = tasks[selected_idx]

    updated = service.toggle_status(task.id)
    if updated:
        status_color = "#00ff00" if updated.status == Task.COMPLETED else "#ff6600"
        console.print(Panel(
            Text(f"[OK] Task {updated.id} is now [bold {status_color}]{updated.status}[/]!", justify="center"),
            title="[bold #00ff00]Updated[/]",
            border_style="#00ff00",
            padding=(1, 2)
        ))
    else:
        console.print(Panel(
            Text("Task not found.", justify="center", style="#ff0000"),
            title="[bold #ff0000]Error[/]",
            border_style="#ff0000",
            padding=(1, 2)
        ))


def handle_main_menu(service: TodoService) -> None:
    """Run the main menu loop.

    Args:
        service: The TodoService instance
    """
    display_welcome()

    while True:
        choice = display_menu()

        if "Add" in choice:
            handle_add_task(service)
        elif "View" in choice:
            handle_view_tasks(service)
        elif "Update" in choice:
            handle_update_task(service)
        elif "Delete" in choice:
            handle_delete_task(service)
        elif "Mark" in choice:
            handle_toggle_status(service)
        elif "Exit" in choice:
            console.print(Panel(
                Text("Goodbye! Thanks for using Todo App!", justify="center", style="#00ff00"),
                title="[bold #ffff00]Farewell[/]",
                border_style="#00ff00",
                padding=(1, 2)
            ))
            break


def handle_exit() -> None:
    """Handle application exit."""
    console.print(Panel(
        Text("Goodbye! Thanks for using Todo App!", justify="center", style="#00ff00"),
        title="[bold #ffff00]Farewell[/]",
        border_style="#00ff00",
        padding=(1, 2)
    ))
