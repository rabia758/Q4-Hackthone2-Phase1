# Todo CLI Application

A simple command-line interface (CLI) application for managing your to-do list. This application allows you to create, list, mark complete/incomplete, and delete tasks directly from your terminal.

## Features

- **Add tasks** with titles and optional descriptions
- **List all tasks** with their status and descriptions
- **Mark tasks as complete/incomplete**
- **Delete tasks** by ID
- **Auto-incrementing task IDs** starting from 1
- **In-memory storage** for tasks (data persists during the session)
- **Clean console user experience**

## Installation

1. Clone or download the project
2. Navigate to the project directory
3. Install the package in development mode:

```bash
pip install -e .
```

## Usage

### Running the Application

After installation, run the application using:

```bash
todo
```

### Available Commands

Once the application is running, you can use the following commands:

- `add <title> [description]` - Add a new task
  - Example: `add "Buy groceries" "Milk, eggs, bread"`

- `list` - List all tasks
  - Shows all tasks with their ID, title, status, and description

- `complete <task_id>` - Mark a task as complete
  - Example: `complete 1`

- `incomplete <task_id>` - Mark a task as incomplete
  - Example: `incomplete 1`

- `delete <task_id>` - Delete a task
  - Example: `delete 1`

- `help` - Show help information
  - Displays all available commands

- `exit` - Exit the application
  - Closes the application

### Example Workflow

```
> add "Buy groceries" "Milk, eggs, bread"
Created task: 1. Buy groceries

> add "Call mom" "Wish her happy birthday"
Created task: 2. Call mom

> list
[1] Buy groceries - incomplete
  Milk, eggs, bread
[2] Call mom - incomplete
  Wish her happy birthday

> complete 1
Task 1 marked as complete.

> list
[1] Buy groceries - complete
  Milk, eggs, bread
[2] Call mom - incomplete
  Wish her happy birthday

> delete 2
Task 2 deleted.

> list
[1] Buy groceries - complete
  Milk, eggs, bread

> exit
```

## Project Structure

```
todo-app/
├── pyproject.toml          # Project configuration and dependencies
├── README.md              # This file
├── CLAUDE.md              # Claude Code rules and instructions
├── GEMINI.md              # Gemini instructions
├── src/                   # Source code directory
│   ├── __init__.py        # Package initialization
│   ├── cli/               # Command-line interface module
│   │   ├── __init__.py
│   │   └── main.py        # Main CLI application
│   ├── models/            # Data models
│   │   ├── __init__.py
│   │   └── task.py        # Task data model
│   └── services/          # Business logic
│       ├── __init__.py
│       └── task_manager.py # Task management service
├── tests/                 # Unit tests
│   ├── __init__.py
│   └── unit/
│       ├── test_models.py
│       └── test_task_manager.py
└── .specify/              # Spec-driven development files
    ├── todo_app.sp.specify.md
    ├── todo_app.sp.plan.md
    └── todo_app.sp.tasks.md
```

## Architecture

The application follows a clean architecture pattern:

- **Models**: Define the data structures (Task model)
- **Services**: Handle business logic (TaskManager service)
- **CLI**: Handle user interface and command parsing

## Testing

Unit tests are included in the `tests/` directory. You can run them using:

```bash
python -m pytest tests/
```

## Requirements

- Python 3.7 or higher

## License

This project is licensed under the MIT License - see the LICENSE file for details.