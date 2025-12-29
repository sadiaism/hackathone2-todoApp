# Todo In-Memory Console App

A simple console-based Todo application written in Python.

## Features

- Add new tasks with title and description
- View all tasks with their status (Pending/Completed)
- Update task title and/or description
- Delete tasks by ID
- Toggle task status between Pending and Completed
- All data stored in-memory (no persistence)

## Getting Started

### Prerequisites

- Python 3.12 or higher

### Running the App

```bash
uv run python main.py
```

## Usage

1. Run the application
2. Select an option from the menu:
   - `1` - Add a new task
   - `2` - View all tasks
   - `3` - Update an existing task
   - `4` - Delete a task
   - `5` - Mark a task as complete/incomplete
   - `6` - Exit the application

## Project Structure

```
src/
├── models/
│   └── task.py          # Task data model
├── services/
│   └── todo_service.py  # Business logic
└── cli/
    └── menu.py          # Command-line interface

tests/
├── unit/                # Unit tests
└── integration/         # End-to-end tests
```

## License

This project is for educational purposes.
