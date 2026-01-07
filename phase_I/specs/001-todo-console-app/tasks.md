# Implementation Tasks: Todo In-Memory Console App

**Feature**: 001-todo-console-app
**Branch**: `001-todo-console-app`
**Created**: 2025-12-29
**Spec**: [spec.md](./spec.md)
**Plan**: [plan.md](./plan.md)

## Overview

This file contains actionable implementation tasks for the Todo Console App, organized by user story to enable independent testing and delivery.

## User Story Summary

| Story | Priority | Goal | Independent Test |
|-------|----------|------|------------------|
| US1 | P1 | Add New Tasks | Add a task and verify it appears with correct ID and "Pending" status |
| US2 | P1 | View All Tasks | View tasks and see all created tasks with correct status |
| US3 | P2 | Update Tasks | Update a task and verify changes are saved |
| US4 | P2 | Delete Tasks | Delete a task and verify it no longer appears |
| US5 | P2 | Toggle Status | Toggle status and verify status changes between Pending/Completed |

## Dependency Graph

```
Phase 1: Setup
    |
    v
Phase 2: Foundational (Task Model + TodoService)
    |
    +-----> US1: Add Tasks (P1) - Can start after Foundational
    +-----> US2: View Tasks (P1) - Can start after Foundational
    |
    +-----> US3: Update Tasks (P2) - Requires US1 (needs task to exist)
    +-----> US4: Delete Tasks (P2) - Requires US1 (needs task to exist)
    +-----> US5: Toggle Status (P2) - Requires US1 (needs task to exist)
    |
    v
Phase 8: Polish (after all stories complete)
```

## Implementation Strategy

**MVP Scope**: Phase 1 + Phase 2 + US1 (Add Tasks) + US2 (View Tasks)

The MVP delivers a functional todo app where users can add and view tasks. This provides immediate value and validates the core data model and CLI interface. P2 features (Update, Delete, Toggle) build on this foundation.

**Incremental Delivery**: Each user story phase is independently testable and provides incremental value. Complete phases in order, testing each before moving to the next.

---

## Phase 1: Project Setup

**Goal**: Initialize project structure and dependencies.

**Independent Test**: Run `python main.py` and see the menu display without errors.

### Tasks

- [X] T001 Create project directory structure: src/, src/models/, src/services/, src/cli/, tests/, tests/unit/, tests/integration/
- [X] T002 Create src/__init__.py to make src a package
- [X] T003 Create src/models/__init__.py
- [X] T004 Create src/services/__init__.py
- [X] T005 Create src/cli/__init__.py
- [X] T006 Create tests/__init__.py
- [X] T007 Create tests/unit/__init__.py
- [X] T008 Create tests/integration/__init__.py
- [X] T009 Create requirements.txt with minimal dependencies (pytest for testing)
- [X] T010 Create README.md with project overview and usage instructions

---

## Phase 2: Foundational Components

**Goal**: Implement the data model and service layer that all user stories depend on.

**Independent Test**: Instantiate TodoService, add a task via code, retrieve it, and verify all attributes.

### Tasks

- [X] T011 [P] Implement Task class in src/models/task.py with id, title, description, status attributes
- [X] T012 [P] Add __init__ method to Task with id (auto-assigned), title, description, status (default "Pending")
- [X] T013 [P] Add __repr__ method to Task for debugging
- [X] T014 [P] Implement TodoService class in src/services/todo_service.py
- [X] T015 [P] Add __init__ to TodoService with _tasks list and _next_id counter
- [X] T016 [P] Implement add_task(title, description) method in TodoService
- [X] T017 [P] Implement get_all_tasks() method in TodoService
- [X] T018 [P] Implement get_task(task_id) method in TodoService
- [X] T019 [P] Implement update_task(task_id, title, description) method in TodoService
- [X] T020 [P] Implement delete_task(task_id) method in TodoService
- [X] T021 [P] Implement toggle_status(task_id) method in TodoService

---

## Phase 3: User Story 1 - Add New Tasks (P1)

**Goal**: Allow users to add new tasks with title and description.

**Independent Test**: Run app, select "Add Task", enter title and description, verify confirmation message appears and task can be viewed.

**Related Requirements**: FR-003, FR-004, FR-005, FR-006, FR-013

### Tasks

- [X] T022 [US1] Implement get_menu_choice() function in src/cli/menu.py to display menu and get user input
- [X] T023 [US1] Implement display_menu() function in src/cli/menu.py with 6 options
- [X] T024 [US1] Implement handle_add_task() function in src/cli/menu.py
- [X] T025 [US1] Prompt for task title and validate non-empty in handle_add_task
- [X] T026 [US1] Prompt for task description in handle_add_task
- [X] T027 [US1] Call TodoService.add_task() and display confirmation with ID

---

## Phase 4: User Story 2 - View All Tasks (P1)

**Goal**: Display all tasks with their ID, title, description, and status.

**Independent Test**: Add multiple tasks, select "View Tasks", verify all tasks appear with correct information.

**Related Requirements**: FR-007, FR-008, FR-015

### Tasks

- [X] T028 [US2] Implement format_task_display(task) function in src/cli/menu.py
- [X] T029 [US2] Implement display_tasks(tasks) function in src/cli/menu.py
- [X] T030 [US2] Implement handle_view_tasks() function in src/cli/menu.py
- [X] T031 [US2] Call TodoService.get_all_tasks() and display all tasks
- [X] T032 [US2] Handle empty task list case with appropriate message

---

## Phase 5: User Story 3 - Update Tasks (P2)

**Goal**: Allow users to modify task title and/or description by ID.

**Independent Test**: Create a task, update it, view tasks, verify changes.

**Related Requirements**: FR-009, FR-010, FR-014

### Tasks

- [X] T033 [US3] Implement get_task_id_input() function in src/cli/menu.py
- [X] T034 [US3] Implement handle_update_task() function in src/cli/menu.py
- [X] T035 [US3] Prompt for task ID and validate format
- [X] T036 [US3] Call TodoService.get_task() to verify task exists
- [X] T037 [US3] Display error if task not found and return to menu
- [X] T038 [US3] Prompt for new title (or Enter to keep current)
- [X] T039 [US3] Prompt for new description (or Enter to keep current)
- [X] T040 [US3] Call TodoService.update_task() with new values
- [X] T041 [US3] Display confirmation message

---

## Phase 6: User Story 4 - Delete Tasks (P2)

**Goal**: Allow users to remove tasks by ID.

**Independent Test**: Create tasks, delete one, view tasks, verify deleted task no longer appears.

**Related Requirements**: FR-011, FR-014, FR-015

### Tasks

- [X] T042 [US4] Implement handle_delete_task() function in src/cli/menu.py
- [X] T043 [US4] Prompt for task ID and validate format
- [X] T044 [US4] Call TodoService.delete_task() to remove task
- [X] T045 [US4] Display error if task not found
- [X] T046 [US4] Display confirmation message on successful delete

---

## Phase 7: User Story 5 - Toggle Status (P2)

**Goal**: Allow users to toggle task status between Pending and Completed.

**Independent Test**: Create a task, mark complete, verify status changes to "Completed", toggle again, verify "Pending".

**Related Requirements**: FR-012, FR-013, FR-014, FR-015

### Tasks

- [X] T047 [US5] Implement handle_toggle_status() function in src/cli/menu.py
- [X] T048 [US5] Prompt for task ID and validate format
- [X] T049 [US5] Call TodoService.toggle_status() to change status
- [X] T050 [US5] Display error if task not found
- [X] T051 [US5] Display confirmation with new status (Pending or Completed)

---

## Phase 8: Polish & Cross-Cutting Concerns

**Goal**: Integrate all components and ensure clean user experience.

**Independent Test**: Run full app workflow: add tasks, view, update, delete, toggle, exit cleanly.

### Tasks

- [X] T052 Create main.py entry point that instantiates TodoService and starts menu loop
- [X] T053 Implement main menu loop in handle_main_menu() function
- [X] T054 Route menu choices to appropriate handler functions
- [X] T055 Handle invalid menu choices with error message
- [X] T056 Implement handle_exit() function to display goodbye and exit
- [X] T057 Ensure all handlers return to main menu after completion
- [X] T058 Test complete user workflow: Add -> View -> Update -> Toggle -> Delete -> Exit

---

## Parallel Execution Opportunities

Within each phase, tasks marked with [P] can be executed in parallel as they operate on different files:

| Phase | Parallel Tasks |
|-------|----------------|
| Phase 2 | T011-T013 (Task model), T014-T021 (TodoService) - These two groups are sequential (service depends on model) |
| Phase 3 | T022-T027 - All sequential (menu building) |
| Phase 4 | T028-T032 - All sequential (view building) |
| Phase 5 | T033-T041 - All sequential (update building) |

**Note**: P2 user stories (US3, US4, US5) can be implemented in parallel after US1 and US2 are complete, since they all depend on the same foundational components.

---

## Task Summary

 | Description | Task| Phase Count |
|-------|-------------|------------|
| Phase 1 | Project Setup | 10 |
| Phase 2 | Foundational Components | 11 |
| Phase 3 | User Story 1 - Add Tasks | 6 |
| Phase 4 | User Story 2 - View Tasks | 5 |
| Phase 5 | User Story 3 - Update Tasks | 9 |
| Phase 6 | User Story 4 - Delete Tasks | 5 |
| Phase 7 | User Story 5 - Toggle Status | 5 |
| Phase 8 | Polish | 7 |
| **Total** | | **58** |

---

## Quick Start for Implementation

1. **Start with Phase 1 & 2** - These establish the foundation
2. **Complete US1 (Phase 3)** - First P1 story, provides immediate value
3. **Complete US2 (Phase 4)** - Second P1 story, completes MVP
4. **Then P2 stories** - US3, US4, US5 can be done in any order
5. **Finish with Phase 8** - Polish and integration

**MVP Checkpoint**: After Phase 4, the app supports adding and viewing tasks. Test this before proceeding to P2 features.
