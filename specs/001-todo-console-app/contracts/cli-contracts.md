# CLI Contracts: Todo In-Memory Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-29

This document defines the user interaction contracts for the console interface.

---

## Menu Display Contract

### Input Format

User enters a number 1-6.

### Output Format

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

### Errors

| Error Type | Message | Handling |
|------------|---------|----------|
| Non-numeric | "Invalid choice. Please enter a number between 1 and 6." | Re-display menu |
| Out of range | "Invalid choice. Please enter a number between 1 and 6." | Re-display menu |

---

## Add Task Contract

### Input Flow

1. Display prompt: `Enter task title: `
2. User enters title (string)
3. Display prompt: `Enter task description: `
4. User enters description (string)

### Output Format (Success)

```
Task added successfully! (ID: {id})
```

### Errors

| Error Type | Message | Handling |
|------------|---------|----------|
| Empty title | "Task title cannot be empty." | Re-prompt for title |
| Empty description | "Task description cannot be empty." | Re-prompt for description |

---

## View Tasks Contract

### Input Flow

None (no input required).

### Output Format

**When tasks exist:**
```
=== Tasks ===
ID | Status    | Title         | Description
---+-----------+---------------+-------------------------
1  | Pending   | Buy groceries | Milk, eggs, bread
2  | Completed | Pay bills     | Electric bill due Friday
```

**When no tasks:**
```
=== Tasks ===
No tasks found. Add a task to get started!
```

### Errors

None.

---

## Update Task Contract

### Input Flow

1. Display prompt: `Enter task ID: `
2. User enters ID (integer)
3. Display prompt: `Enter new title (or press Enter to keep current): `
4. User enters title or presses Enter
5. Display prompt: `Enter new description (or press Enter to keep current): `
6. User enters description or presses Enter

### Output Format (Success)

```
Task {id} updated successfully!
```

### Output Format (Not Found)

```
Task not found.
```

### Errors

| Error Type | Message | Handling |
|------------|---------|----------|
| Invalid ID format | "Please enter a valid number." | Re-prompt |
| Task not found | "Task not found." | Return to menu |

---

## Delete Task Contract

### Input Flow

1. Display prompt: `Enter task ID: `
2. User enters ID (integer)

### Output Format (Success)

```
Task {id} deleted successfully!
```

### Output Format (Not Found)

```
Task not found.
```

### Errors

| Error Type | Message | Handling |
|------------|---------|----------|
| Invalid ID format | "Please enter a valid number." | Re-prompt |
| Task not found | "Task not found." | Return to menu |

---

## Toggle Status Contract

### Input Flow

1. Display prompt: `Enter task ID: `
2. User enters ID (integer)

### Output Format (Success - Pending to Completed)

```
Task {id} marked as Completed!
```

### Output Format (Success - Completed to Pending)

```
Task {id} marked as Pending!
```

### Output Format (Not Found)

```
Task not found.
```

### Errors

| Error Type | Message | Handling |
|------------|---------|----------|
| Invalid ID format | "Please enter a valid number." | Re-prompt |
| Task not found | "Task not found." | Return to menu |

---

## Exit Contract

### Input Flow

User selects option 6.

### Output Format

```
Goodbye!
```

### Post-condition

Application terminates with exit code 0.
