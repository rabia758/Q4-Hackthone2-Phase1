import unittest
from src.services.task_manager import TaskManager
from src.models.task import Task

class TestTaskManager(unittest.TestCase):

    def setUp(self):
        """Set up a new TaskManager for each test."""
        self.task_manager = TaskManager()

    def test_create_task(self):
        """Test creating a new task."""
        task = self.task_manager.create_task("Test Task", "This is a test task.")
        self.assertIsInstance(task, Task)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "This is a test task.")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.status, "incomplete")

    def test_list_tasks(self):
        """Test listing all tasks."""
        self.task_manager.create_task("Task 1")
        self.task_manager.create_task("Task 2")
        tasks = self.task_manager.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

    def test_list_tasks_empty(self):
        """Test listing tasks when the list is empty."""
        tasks = self.task_manager.list_tasks()
        self.assertEqual(len(tasks), 0)

    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = self.task_manager.create_task("Test Task")
        updated_task = self.task_manager.mark_complete(task.id)
        self.assertEqual(updated_task.status, "complete")

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.task_manager.create_task("Test Task")
        self.task_manager.mark_complete(task.id)
        updated_task = self.task_manager.mark_incomplete(task.id)
        self.assertEqual(updated_task.status, "incomplete")

    def test_mark_complete_invalid_task(self):
        """Test marking a non-existent task as complete."""
        updated_task = self.task_manager.mark_complete(999)
        self.assertIsNone(updated_task)

    def test_delete_task(self):
        """Test deleting a task."""
        task = self.task_manager.create_task("Test Task")
        self.assertEqual(len(self.task_manager.list_tasks()), 1)
        deleted = self.task_manager.delete_task(task.id)
        self.assertTrue(deleted)
        self.assertEqual(len(self.task_manager.list_tasks()), 0)

    def test_delete_invalid_task(self):
        """Test deleting a non-existent task."""
        self.task_manager.create_task("Test Task")
        self.assertEqual(len(self.task_manager.list_tasks()), 1)
        deleted = self.task_manager.delete_task(999)
        self.assertFalse(deleted)
        self.assertEqual(len(self.task_manager.list_tasks()), 1)

if __name__ == '__main__':
    unittest.main()
