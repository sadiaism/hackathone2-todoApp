# Quick Start: Todo In-Memory Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-29

## Running the Application

### Prerequisites

- Python 3.6 or higher
- No external dependencies required

### Start the App

```bash
python main.py
```

### Menu Options

```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6):
```

## User Guide

### Adding a Task

1. Select option `1`
2. Enter task title when prompted
3. Enter task description when prompted
4. Task is created with unique ID and "Pending" status
5. Confirmation message displayed

### Viewing Tasks

1. Select option `2`
2. All tasks are displayed with ID, title, description, and status
3. Tasks are shown in creation order

### Updating a Task

1. Select option `3`
2. Enter the task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)
5. Confirmation message displayed

### Deleting a Task

1. Select option `4`
2. Enter the task ID to delete
3. Confirmation message displayed

### Toggling Status

1. Select option `5`
2. Enter the task ID
3. Status toggles between "Pending" and "Completed"
4. New status displayed

### Exiting

1. Select option `6`
2. Application closes cleanly

## Example Session

```
=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 1

Enter task title: Buy groceries
Enter task description: Milk, eggs, bread

Task added successfully! (ID: 1)

=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 2

=== Tasks ===
ID | Status    | Title
---+-----------+-------------
1  | Pending   | Buy groceries

=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 5

Enter task ID: 1

Task 1 marked as Completed!

=== Todo App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 6

Goodbye!
```

## Error Handling

### Invalid Menu Choice

```
Enter your choice (1-6): 9

Invalid choice. Please enter a number between 1 and 6.
```

### Task Not Found

```
Enter task ID: 999

Task not found.
```

### Empty Task List

```
=== Tasks ===
No tasks found. Add a task to get started!
```
