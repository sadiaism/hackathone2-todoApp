#!/usr/bin/env python
"""Entry point for the Todo Console App."""

from src.services.todo_service import TodoService
from src.cli.menu import handle_main_menu


def main() -> None:
    """Run the Todo application."""
    service = TodoService()
    handle_main_menu(service)


if __name__ == "__main__":
    main()
