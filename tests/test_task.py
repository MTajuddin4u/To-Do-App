"""Unit tests for Task model."""

import unittest
from todo.models.task import Task


class TestTask(unittest.TestCase):
    """Test suite for Task model."""

    def test_valid_task_creation(self):
        """Test that a valid task can be created."""
        task = Task(task_id=1, description="Buy groceries")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Buy groceries")
        self.assertFalse(task.is_complete)

    def test_task_with_complete_status(self):
        """Test that a task can be created with complete status."""
        task = Task(task_id=1, description="Buy groceries", is_complete=True)
        self.assertTrue(task.is_complete)

    def test_empty_description_raises_error(self):
        """Test that empty description raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, description="")
        self.assertIn("cannot be empty", str(context.exception))

    def test_whitespace_only_description_raises_error(self):
        """Test that whitespace-only description raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, description="   ")
        self.assertIn("cannot be empty", str(context.exception))

    def test_too_long_description_raises_error(self):
        """Test that description exceeding 500 characters raises ValueError."""
        long_desc = "a" * 501  # 501 characters
        with self.assertRaises(ValueError) as context:
            Task(task_id=1, description=long_desc)
        self.assertIn("cannot exceed 500 characters", str(context.exception))

    def test_max_length_description_accepted(self):
        """Test that exactly 500 character description is accepted."""
        long_desc = "a" * 500  # 500 characters
        task = Task(task_id=1, description=long_desc)
        self.assertEqual(len(task.description), 500)

    def test_description_whitespace_trimmed(self):
        """Test that leading/trailing whitespace is trimmed."""
        task = Task(task_id=1, description="  Buy groceries  ")
        self.assertEqual(task.description, "Buy groceries")

    def test_to_dict_output(self):
        """Test that to_dict() returns correct dictionary format."""
        task = Task(task_id=1, description="Buy groceries", is_complete=True)
        result = task.to_dict()
        expected = {
            "id": 1,
            "description": "Buy groceries",
            "is_complete": True,
        }
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
