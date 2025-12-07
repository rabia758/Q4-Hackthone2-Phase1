# Tasks: Basic-level CLI Todo System

**Input**: Design documents from `.specify/`
**Prerequisites**: `todo_app.sp.plan.md`, `todo_app.sp.specify.md`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [ ] T001 Create project directories: `src/models`, `src/services`, `src/cli`, `tests/unit`
- [ ] T002 Create `__init__.py` files in `src/`, `src/models/`, `src/services/`, `src/cli/` to define them as Python packages.

---

## Phase 2: User Story 1 - Create and List Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to create tasks and view a list of all their tasks.

**Independent Test**: Create several tasks and verify they appear correctly when listed.

### Tests for User Story 1 ⚠️
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T003 [P] [US1] In `tests/unit/test_models.py`, write a test to verify the `Task` model initializes correctly.
- [ ] T004 [US1] In `tests/unit/test_task_manager.py`, write tests for `create_task` and `list_tasks` in the `TaskManager` service.

### Implementation for User Story 1

- [ ] T005 [P] [US1] Create the `Task` data model in `src/models/task.py` with `id`, `title`, `description`, and `status` attributes.
- [ ] T006 [US1] In `src/services/task_manager.py`, implement the `TaskManager` class. It should manage tasks in an in-memory list. Implement the `create_task` and `list_tasks` methods.
- [ ] T007 [US1] In `src/cli/main.py`, implement the main application loop. Add CLI commands for `add` and `list` that call the corresponding `TaskManager` methods and print the results to the console.

**Checkpoint**: User Story 1 should be fully functional and testable independently.

---

## Phase 3: User Story 2 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Allow users to change the status of a task to complete or incomplete.

**Independent Test**: Create a task, mark it complete, list tasks to verify status change. Then mark it incomplete and verify again.

### Tests for User Story 2 ⚠️

- [ ] T008 [US2] In `tests/unit/test_task_manager.py`, write tests for `mark_complete` and `mark_incomplete` methods.

### Implementation for User Story 2

- [ ] T009 [US2] In `src/services/task_manager.py`, implement the `mark_complete` and `mark_incomplete` methods within the `TaskManager` class.
- [ ] T010 [US2] In `src/cli/main.py`, add `complete` and `incomplete` commands that take a task ID and call the corresponding `TaskManager` methods.

**Checkpoint**: User Stories 1 AND 2 should both work independently.

---

## Phase 4: User Story 3 - Delete Task (Priority: P2)

**Goal**: Allow users to remove tasks from their to-do list.

**Independent Test**: Create a task, delete it, and then list tasks to ensure it has been removed.

### Tests for User Story 3 ⚠️

- [ ] T011 [US3] In `tests/unit/test_task_manager.py`, write a test for the `delete_task` method.

### Implementation for User Story 3

- [ ] T012 [US3] In `src/services/task_manager.py`, implement the `delete_task` method in the `TaskManager` class.
- [ ] T013 [US3] In `src/cli/main.py`, add a `delete` command that takes a task ID and calls the `TaskManager`'s delete method.

**Checkpoint**: All user stories should now be independently functional.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories.

- [ ] T014 Refine all console outputs in `src/cli/main.py` for a cleaner, more intuitive user experience.
- [ ] T015 Implement robust error handling in `src/cli/main.py` for invalid commands and non-existent task IDs, providing clear feedback to the user.
