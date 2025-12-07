# Feature Specification: Basic-level CLI Todo System

**Feature Branch**: `feature/todo-cli`
**Created**: December 7, 2025
**Status**: Draft
**Input**: User description: "Basic-level CLI Todo system with in-memory storage, auto-incrementing task IDs, and clean console UX."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and List Tasks (Priority: P1)

As a user, I want to create new tasks with optional titles and descriptions, and then view a list of all my tasks to keep track of what I need to do.

**Why this priority**: This is the fundamental core functionality of any to-do list application. Without creating and listing, the application provides no value.

**Independent Test**: Can be fully tested by creating multiple tasks and then listing them. The output should show all created tasks with their assigned IDs, titles, descriptions, and initial incomplete status.

**Acceptance Scenarios**:

1.  **Given** the application is running, **When** I input a command to create a task with a title "Buy groceries", **Then** a new task is created with a unique ID, title "Buy groceries", an empty description, and status "incomplete".
2.  **Given** a task "Buy groceries" exists, **When** I input a command to create another task with title "Call mom" and description "Wish her happy birthday", **Then** a new task is created with a unique ID (incremented from the previous one), title "Call mom", description "Wish her happy birthday", and status "incomplete".
3.  **Given** multiple tasks exist, **When** I input a command to list all tasks, **Then** all tasks are displayed with their ID, title, description, and status in a clear console format.

---

### User Story 2 - Mark Task Complete/Incomplete (Priority: P1)

As a user, I want to be able to mark tasks as complete once I've finished them, and also mark them as incomplete if I made a mistake or need to revisit them.

**Why this priority**: Managing task status is crucial for a to-do list. Without this, tasks cannot reflect their current state of progress.

**Independent Test**: Can be fully tested by creating a task, marking it complete, and then marking it incomplete. Listing tasks after each step should reflect the status change.

**Acceptance Scenarios**:

1.  **Given** a task with ID X exists and is incomplete, **When** I input a command to mark task X as complete, **Then** task X's status changes to "complete".
2.  **Given** a task with ID Y exists and is complete, **When** I input a command to mark task Y as incomplete, **Then** task Y's status changes to "incomplete".
3.  **Given** a task with an invalid ID, **When** I try to mark it complete or incomplete, **Then** an error message is displayed, and no task status changes.

---

### User Story 3 - Delete Task (Priority: P2)

As a user, I want to delete tasks that are no longer relevant to keep my to-do list tidy.

**Why this priority**: Task deletion is important for maintenance, but not as critical as creating, listing, or managing status for the basic utility.

**Independent Test**: Can be fully tested by creating a task, then deleting it. Listing tasks afterwards should show the task is no longer present.

**Acceptance Scenarios**:

1.  **Given** a task with ID Z exists, **When** I input a command to delete task Z, **Then** task Z is removed from the list of tasks.
2.  **Given** a task with an invalid ID, **When** I try to delete it, **Then** an error message is displayed, and no tasks are removed.

---

### Edge Cases

-   **What happens when** a user tries to create a task without any title or description?
    *   The task should still be created with an auto-incremented ID, empty title/description, and "incomplete" status.
-   **How does the system handle** an invalid task ID for mark\_complete, mark\_incomplete, or delete\_task operations?
    *   An informative error message should be displayed, and the application state (task list) should remain unchanged.
-   **What happens when** there are no tasks and the user tries to list them?
    *   A message indicating an empty to-do list should be displayed.

## Requirements *(mandatory)*

### Functional Requirements

-   **FR-001**: The system MUST allow users to create a new task with an optional title (string) and an optional description (string).
-   **FR-002**: The system MUST assign a unique, auto-incrementing integer ID to each new task.
-   **FR-003**: The system MUST allow users to delete a task by providing its integer ID.
-   **FR-004**: The system MUST allow users to mark a task as complete by providing its integer ID.
-   **FR-005**: The system MUST allow users to mark a task as incomplete by providing its integer ID.
-   **FR-006**: The system MUST display all current tasks, including their ID, title, description, and status (complete/incomplete), in a clear console format.
-   **FR-007**: The system MUST provide feedback to the user for all successful operations (e.g., "Task created", "Task marked complete").
-   **FR-008**: The system MUST display an error message if an operation is attempted with an invalid or non-existent task ID.

### Key Entities *(include if feature involves data)*

-   **Task**: Represents a single item on the to-do list.
    -   `id`: int (unique, auto-incremented)
    -   `title`: string (optional, default empty)
    -   `description`: string (optional, default empty)
    -   `status`: string (e.g., "incomplete", "complete", default "incomplete")

## Success Criteria *(mandatory)*

### Measurable Outcomes

-   **SC-001**: Users can successfully create, list, mark complete/incomplete, and delete tasks using clear CLI commands.
-   **SC-002**: Task IDs are consistently auto-incremented starting from 1.
-   **SC-003**: The application maintains a clean and clear console user experience, providing intuitive prompts and informative feedback.
-   **SC-004**: All operations against non-existent task IDs result in appropriate error messages without crashing the application.
