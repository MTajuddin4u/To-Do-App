---
description: "Task list for Phase I todo console implementation"
---

# Tasks: Basic Todo Console Application (Phase I)

**Input**: Design documents from `specs/001-basic-todo-console/`
**Prerequisites**: [plan.md](plan.md) (required), [spec.md](spec.md) (required for user stories)

**Tests**: Task tests included - all core functionality must be tested.

**Organization**: Tasks are grouped by component to enable independent implementation and testing.

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **Include exact file paths** in descriptions

---

## Phase 1: Project Setup

**Purpose**: Initialize project structure and configuration

- [X] T001 Create `src/todo/__init__.py` package marker
- [X] T002 Create `src/todo/models/__init__.py` package marker
- [X] T003 Create `src/todo/services/__init__.py` package marker
- [X] T004 Create `src/todo/cli/__init__.py` package marker
- [X] T005 Create `tests/__init__.py` package marker

**Checkpoint**: Project structure ready

---

## Phase 2: Task Model (Data Layer)

**Purpose**: Define Task data model with validation - all operations depend on this

**Dependencies**: Phase 1 complete

### Implementation for Task Model

- [X] T010 Create `src/todo/models/task.py` with Task class
  - Attributes: `id` (int), `description` (str), `is_complete` (bool)
  - Constructor validates description length (1-500 chars)
  - Methods: `to_dict()` for display formatting
- [X] T011 [P] Create `tests/test_task.py` with Task model tests
  - Test valid task creation
  - Test description validation (empty, too long)
  - Test `to_dict()` output format

**Checkpoint**: Task model validated and tested

---

## Phase 3: Task Service (Business Logic)

**Purpose**: In-memory storage and CRUD operations - all CLI commands depend on this

**Dependencies**: Phase 2 complete (Task model required)

### Implementation for TaskService

- [X] T020 Create `src/todo/services/task_service.py` with TaskService class
  - `_tasks`: List[Task] (in-memory storage)
  - `_next_id`: int (auto-increment counter, starts at 1)
  - `add_task(description: str) -> Task`: Creates task with unique ID
  - `get_all_tasks() -> List[Task]`: Returns copy of task list
  - `get_task_by_id(task_id: int) -> Task | None`: Finds task by ID
  - `update_task(task_id: int, new_description: str) -> bool`: Updates description
  - `delete_task(task_id: int) -> bool`: Removes task from list
  - `mark_complete(task_id: int) -> bool`: Sets is_complete=True
  - `mark_incomplete(task_id: int) -> bool`: Sets is_complete=False
  - `has_tasks() -> bool`: Checks if any tasks exist
- [X] T021 [P] Create `tests/test_task_service.py` with TaskService tests
  - Test add_task and ID generation
  - Test get_all_tasks returns correct list
  - Test get_task_by_id (valid and invalid IDs)
  - Test update_task (valid and invalid IDs)
  - Test delete_task (valid and invalid IDs)
  - Test mark_complete/incomplete (valid and invalid IDs)

**Checkpoint**: TaskService validated and tested

---

## Phase 4: CLI Menu (User Interface)

**Purpose**: Build menu system and application loop - depends on TaskService

**Dependencies**: Phase 3 complete (TaskService required)

### Implementation for CLI Menu

- [X] T030 Create `src/todo/cli/menu.py` with Application class
  - `run()`: Main application loop
  - `display_menu()`: Shows 6 menu options
  - `get_user_choice()`: Validates and returns menu selection
  - `handle_add_task()`: Prompts for description, calls TaskService
  - `handle_view_tasks()`: Displays all tasks with status
  - `handle_update_task()`: Prompts for ID and new description
  - `handle_delete_task()`: Prompts for ID, confirms deletion
  - `handle_mark_complete()`: Prompts for ID, marks complete
  - `handle_mark_incomplete()`: Prompts for ID, marks incomplete
  - `handle_exit()`: Exits application gracefully
  - Input validation for all numeric inputs
  - Error message display helper method

**Checkpoint**: Full application functional

---

## Phase 5: Application Entry Point

**Purpose**: Create runnable application

**Dependencies**: Phase 4 complete (CLI Menu required)

- [X] T040 Create `src/main.py` with application entry point
  - Imports Application from todo.cli.menu
  - Calls `app.run()` when executed directly
- [X] T041 [P] Verify application runs: `python src/main.py`
  - Test menu displays correctly
  - Test add and view operations
  - Test input validation errors

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Task Model (Phase 2)**: Depends on Setup completion - BLOCKS TaskService
- **Task Service (Phase 3)**: Depends on Task Model completion - BLOCKS CLI
- **CLI Menu (Phase 4)**: Depends on Task Service completion - BLOCKS Entry Point
- **Entry Point (Phase 5)**: Depends on CLI Menu completion - FINAL

### Within Each Phase

- Tests (T011, T021) can run in parallel with implementation (T010, T020)
- Parallel tasks marked with [P] can run simultaneously
- Each phase complete before moving to next

### Parallel Opportunities

- T001-T005 can run in parallel
- T010 and T011 can run in parallel
- T020 and T021 can run in parallel
- T040 and T041 can run in parallel

---

## Implementation Strategy

### Sequential Flow (Recommended)

1. Complete Phase 1: Setup
2. Complete Phase 2: Task Model (T010, T011)
3. Complete Phase 3: TaskService (T020, T021)
4. Complete Phase 4: CLI Menu (T030)
5. Complete Phase 5: Entry Point (T040, T041)
6. Final integration test (T041)

### Independent Testing

- Task model (T011) can be tested independently
- TaskService (T021) can be tested with mock Task
- CLI integration test (T041) verifies full stack

---

## Reference: Spec Alignment

| Task | User Story | FR Reference |
|------|------------|--------------|
| T010-T011 | N/A | Task entity definition |
| T020 | US1-US5 | FR-001 through FR-006 |
| T030 | US1-US5 | FR-010 (CLI interface) |
| T040-T041 | All | FR-011, FR-013 |

## Notes

- [P] tasks = different files, no dependencies
- Commit after each task or logical group
- Stop at any checkpoint to validate independently
- Avoid: vague tasks, same file conflicts, premature optimization
