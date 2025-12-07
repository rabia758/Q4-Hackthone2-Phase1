from src.services.task_manager import TaskManager

def main():
    """Main function for the to-do list CLI application."""
    task_manager = TaskManager()

    print("Welcome to the To-Do List App!")

    while True:
        command = input("> ").strip().lower()

        if command == "exit":
            break

        elif command.startswith("add"):
            parts = command.split(maxsplit=2)
            if len(parts) > 1:
                title = parts[1]
                description = parts[2] if len(parts) > 2 else ""
                task = task_manager.create_task(title, description)
                print(f"Created task: {task.id}. {task.title}")
            else:
                print("Usage: add <title> [description]")

        elif command == "list":
            tasks = task_manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    print(f"[{task.id}] {task.title} - {task.status}")
                    if task.description:
                        print(f"  {task.description}")

        elif command.startswith("complete"):
            parts = command.split(maxsplit=1)
            if len(parts) > 1 and parts[1].isdigit():
                task_id = int(parts[1])
                task = task_manager.mark_complete(task_id)
                if task:
                    print(f"Task {task.id} marked as complete.")
                else:
                    print("Task not found.")
            else:
                print("Usage: complete <task_id>")

        elif command.startswith("incomplete"):
            parts = command.split(maxsplit=1)
            if len(parts) > 1 and parts[1].isdigit():
                task_id = int(parts[1])
                task = task_manager.mark_incomplete(task_id)
                if task:
                    print(f"Task {task.id} marked as incomplete.")
                else:
                    print("Task not found.")
            else:
                print("Usage: incomplete <task_id>")

        elif command.startswith("delete"):
            parts = command.split(maxsplit=1)
            if len(parts) > 1 and parts[1].isdigit():
                task_id = int(parts[1])
                if task_manager.delete_task(task_id):
                    print(f"Task {task_id} deleted.")
                else:
                    print("Task not found.")
            else:
                print("Usage: delete <task_id>")

        elif command == "help":
            print("Commands:")
            print("  add <title> [description] - Add a new task")
            print("  list                      - List all tasks")
            print("  complete <task_id>        - Mark a task as complete")
            print("  incomplete <task_id>      - Mark a task as incomplete")
            print("  delete <task_id>          - Delete a task")
            print("  exit                      - Exit the application")
        
        else:
            print("Unknown command. Type 'help' for a list of commands.")

if __name__ == "__main__":
    main()
