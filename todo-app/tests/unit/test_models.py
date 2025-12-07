import unittest
from src.models.task import Task

class TestTaskModel(unittest.TestCase):

    def test_task_initialization(self):
        """Test that a Task object is initialized correctly."""
        task = Task(id=1, title="Test Title", description="Test Description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "incomplete")

    def test_task_default_values(self):
        """Test that a Task object has correct default values."""
        task = Task(id=2)
        self.assertEqual(task.id, 2)
        self.assertEqual(task.title, "")
        self.assertEqual(task.description, "")
        self.assertEqual(task.status, "incomplete")

if __name__ == '__main__':
    unittest.main()
