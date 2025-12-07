from typing import List, Optional
from src.models.task import Task

class TaskManager:
    """Manages tasks in the to-do list."""

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """Creates a new task and adds it to the list."""
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """Returns the list of all tasks."""
        return self._tasks

    def get_task(self, task_id: int) -> Optional[Task]:
        """Gets a task by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_complete(self, task_id: int) -> Optional[Task]:
        """Marks a task as complete."""
        task = self.get_task(task_id)
        if task:
            task.status = "complete"
        return task

    def mark_incomplete(self, task_id: int) -> Optional[Task]:
        """Marks a task as incomplete."""
        task = self.get_task(task_id)
        if task:
            task.status = "incomplete"
        return task

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        task = self.get_task(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False
