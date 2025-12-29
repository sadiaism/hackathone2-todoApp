# Data Model: Todo In-Memory Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-29

## Entities

### Task

Represents a todo item that users can create, view, update, and manage.

#### Fields

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | `int` | Unique, Non-null, Positive | Auto-assigned sequential integer starting from 1 |
| `title` | `str` | Non-empty, Max 200 chars | Brief description of the task |
| `description` | `str` | Optional, Max 1000 chars | Detailed information about the task |
| `status` | `str` | Enum: "Pending", "Completed" | Current state of the task |

#### State Transitions

```
Created (Pending)
    |
    +-- Toggle --> Completed
    |
    +-- Toggle --> Pending
    |
    +-- Delete --> (Removed from system)
```

#### Validation Rules

1. Title must be non-empty after stripping whitespace
2. ID must exist in the task collection
3. Status must be one of the two valid values

#### Relationships

- Tasks are stored in a single collection (list) within TodoService
- No foreign keys or cross-references between tasks
- No user ownership (single-user app per specification)

---

## Service Layer

### TodoService

Manages the collection of tasks and provides CRUD operations.

#### State

| Attribute | Type | Description |
|-----------|------|-------------|
| `_tasks` | `List[Task]` | In-memory list of all tasks |
| `_next_id` | `int` | Counter for next auto-assigned ID |

#### Methods

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `add_task(title, description)` | `title: str`, `description: str` | `Task` | Creates and returns new task |
| `get_all_tasks()` | None | `List[Task]` | Returns all tasks in ID order |
| `get_task(task_id)` | `task_id: int` | `Task \| None` | Finds task by ID, None if not found |
| `update_task(task_id, title, description)` | `task_id: int`, `title: str \| None`, `description: str \| None` | `Task \| None` | Updates task, returns updated or None |
| `delete_task(task_id)` | `task_id: int` | `bool` | True if deleted, False if not found |
| `toggle_status(task_id)` | `task_id: int` | `Task \| None` | Toggles status, returns task or None |

---

## Usage Examples

### Creating a Task

```python
service = TodoService()
task = service.add_task("Buy groceries", "Milk, eggs, bread")
# task.id == 1
# task.status == "Pending"
```

### Viewing All Tasks

```python
service = TodoService()
service.add_task("Task 1", "Description 1")
service.add_task("Task 2", "Description 2")
tasks = service.get_all_tasks()
# len(tasks) == 2
# tasks[0].id == 1
# tasks[1].id == 2
```

### Updating a Task

```python
task = service.get_task(1)
updated = service.update_task(1, "New Title", "New Description")
# updated.title == "New Title"
```

### Toggling Status

```python
task = service.get_task(1)
toggled = service.toggle_status(1)
# toggled.status == "Completed"
toggled = service.toggle_status(1)
# toggled.status == "Pending"
```

### Deleting a Task

```python
result = service.delete_task(1)
# result == True
result = service.delete_task(999)
# result == False
```
