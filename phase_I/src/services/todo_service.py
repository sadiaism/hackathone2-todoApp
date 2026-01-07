"""TodoService for managing tasks in-memory."""

from typing import List, Optional
from src.models.task import Task


class TodoService:
    """Service for managing todo tasks with in-memory storage."""

    def __init__(self) -> None:
        """Initialize the TodoService with empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str) -> Task:
        """Create and add a new task.

        Args:
            title: Brief description of the task
            description: Detailed information about the task

        Returns:
            The newly created Task
        """
        task = Task(task_id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks in ID order.

        Returns:
            List of all tasks
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Optional[Task]:
        """Find a task by ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            The Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> Optional[Task]:
        """Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (or None to keep current)
            description: New description (or None to keep current)

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deleted, False if not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def toggle_status(self, task_id: int) -> Optional[Task]:
        """Toggle task status between Pending and Completed.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return None

        task.status = (Task.COMPLETED if task.status == Task.PENDING
                       else Task.PENDING)
        return task
