# Implementation Plan: Todo In-Memory Console App

**Branch**: `001-todo-console-app` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-console-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a console-based Todo app in Python that stores tasks in memory. The application provides a menu-driven interface for adding, viewing, updating, deleting, and toggling task completion status. All data persists in-memory during the session with no external storage requirements. The implementation follows spec-driven development with clean code principles as defined in the project constitution.

## Technical Context

**Language/Version**: Python 3.6+ (uses f-strings, type hints)
**Primary Dependencies**: Standard library only (no external packages required)
**Storage**: In-memory Python list (per constitution - no external storage permitted)
**Testing**: pytest (standard Python testing framework)
**Target Platform**: Cross-platform (Windows, macOS, Linux with Python 3.6+)
**Project Type**: Single project (console application)
**Performance Goals**: Minimal - single user, in-memory operations (<100ms response)
**Constraints**: CLI-only interface, in-memory storage, no persistence between sessions
**Scale/Scope**: Single user, unlimited tasks within session memory

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Agentic Code Generation | ✅ PASS | All code generated via Claude Code |
| II. Spec-Driven Development | ✅ PASS | Spec created before planning |
| III. Clean Code Principles | ✅ PASS | Meaningful naming, single responsibility |
| IV. In-Memory Storage | ✅ PASS | Using Python list, no external storage |
| V. CLI-First Interface | ✅ PASS | Menu-driven console interface |
| VI. Structured Iteration | ✅ PASS | Following spec→plan→tasks→implement workflow |

**Result**: ALL GATES PASS - No violations detected. Proceed to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-console-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py          # Task class definition
├── services/
│   ├── __init__.py
│   └── todo_service.py  # TodoService with CRUD operations
└── cli/
    ├── __init__.py
    └── menu.py          # CLI menu and input handling

tests/
├── __init__.py
├── unit/
│   ├── test_task.py     # Unit tests for Task model
│   └── test_service.py  # Unit tests for TodoService
└── integration/
    └── test_cli.py      # End-to-end CLI tests

main.py                  # Application entry point
requirements.txt          # Python dependencies (minimal)
```

**Structure Decision**: Single project structure as specified in the constitution. The `src/` directory contains three packages: `models/` for data structures, `services/` for business logic, and `cli/` for user interface. All code generated via Claude Code following clean code principles.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No complexity violations detected. The implementation follows all constitutional principles with minimal, focused code structure.

---

## Phase 0: Research & Clarifications

No research needed - all technical decisions are straightforward based on:
- Constitution specifies in-memory storage (Python list)
- Constitution specifies CLI interface (standard input/output)
- No external dependencies required for this feature scope

### Resolved Clarifications

| Item | Decision | Rationale |
|------|----------|-----------|
| Python version | 3.6+ | Supports f-strings and type hints for clean code |
| Data structure | List of Task objects | Simple, in-memory, per constitution |
| Task ID generation | Sequential integer | Simple, deterministic, meets spec |
| Status representation | String enum ("Pending"/"Completed") | Human-readable, matches spec |

---

## Phase 1: Design & Contracts

### Data Model (see data-model.md)

The Task entity has four fields:
- `id`: Integer, unique, auto-assigned sequentially starting from 1
- `title`: String, non-empty
- `description`: String, can be empty
- `status`: String enum, either "Pending" or "Completed"

### API Contracts (see contracts/)

Since this is a CLI application, "contracts" define the user interaction patterns:

| Operation | Input | Output | Errors |
|-----------|-------|--------|--------|
| Add Task | title (str), description (str) | Confirmation message | Invalid input |
| View Tasks | None | Task list display | Empty list message |
| Update Task | task_id (int), [title], [description] | Confirmation message | Invalid ID |
| Delete Task | task_id (int) | Confirmation message | Invalid ID |
| Toggle Status | task_id (int) | Confirmation + new status | Invalid ID |
| Exit | None | Clean exit | N/A |

### Quick Start (see quickstart.md)

Running the application:
```bash
python main.py
```

---

## Phase 2: Task Breakdown

Run `/sp.tasks` to generate actionable implementation tasks from this plan.
