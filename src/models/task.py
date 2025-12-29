"""Task data model for the Todo application."""


class Task:
    """Represents a todo task with ID, title, description, and status."""

    PENDING = "Pending"
    COMPLETED = "Completed"

    def __init__(self, task_id: int, title: str, description: str, status: str = PENDING) -> None:
        """Initialize a Task.

        Args:
            task_id: Unique identifier for the task
            title: Brief description of the task
            description: Detailed information about the task
            status: Current status (Pending or Completed)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status

    def __repr__(self) -> str:
        """Return a string representation of the Task for debugging."""
        return f"Task(id={self.id}, title={self.title!r}, status={self.status!r})"

    def __eq__(self, other: object) -> bool:
        """Check equality based on task attributes."""
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.status == other.status)
