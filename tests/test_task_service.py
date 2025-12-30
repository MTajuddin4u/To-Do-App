"""Unit tests for TaskService."""

import unittest
from todo.models.task import Task
from todo.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """Test suite for TaskService."""

    def setUp(self):
        """Create a fresh TaskService for each test."""
        self.service = TaskService()

    def test_add_task_generates_unique_ids(self):
        """Test that add_task generates unique auto-incrementing IDs."""
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)

    def test_add_task_returns_created_task(self):
        """Test that add_task returns the created Task object."""
        task = self.service.add_task("Buy groceries")
        self.assertEqual(task.description, "Buy groceries")
        self.assertFalse(task.is_complete)

    def test_get_all_tasks_returns_copy(self):
        """Test that get_all_tasks returns a copy, not reference."""
        task = self.service.add_task("Test task")
        tasks = self.service.get_all_tasks()
        tasks.append(Task(task_id=99, description="External task"))

        # Original list should not be affected
        original_tasks = self.service.get_all_tasks()
        self.assertEqual(len(original_tasks), 1)
        self.assertEqual(original_tasks[0].id, 1)

    def test_get_task_by_id_valid(self):
        """Test getting a task by valid ID."""
        task = self.service.add_task("Find me")
        found = self.service.get_task_by_id(task.id)
        self.assertIsNotNone(found)
        self.assertEqual(found.description, "Find me")

    def test_get_task_by_id_invalid(self):
        """Test getting a task with invalid ID returns None."""
        self.service.add_task("Test")
        found = self.service.get_task_by_id(999)
        self.assertIsNone(found)

    def test_update_task_valid(self):
        """Test updating a task with valid ID."""
        task = self.service.add_task("Original description")
        result = self.service.update_task(task.id, "Updated description")
        self.assertTrue(result)
        updated = self.service.get_task_by_id(task.id)
        self.assertEqual(updated.description, "Updated description")

    def test_update_task_invalid_id(self):
        """Test updating with invalid ID returns False."""
        result = self.service.update_task(999, "New description")
        self.assertFalse(result)

    def test_update_task_empty_description_raises_error(self):
        """Test that updating with empty description raises ValueError."""
        task = self.service.add_task("Test")
        with self.assertRaises(ValueError) as context:
            self.service.update_task(task.id, "")
        self.assertIn("cannot be empty", str(context.exception))

    def test_delete_task_valid(self):
        """Test deleting a task with valid ID."""
        task = self.service.add_task("Delete me")
        result = self.service.delete_task(task.id)
        self.assertTrue(result)
        self.assertEqual(len(self.service.get_all_tasks()), 0)

    def test_delete_task_invalid_id(self):
        """Test deleting with invalid ID returns False."""
        self.service.add_task("Keep me")
        result = self.service.delete_task(999)
        self.assertFalse(result)
        self.assertEqual(len(self.service.get_all_tasks()), 1)

    def test_mark_complete_valid(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Complete me")
        result = self.service.mark_complete(task.id)
        self.assertTrue(result)
        updated = self.service.get_task_by_id(task.id)
        self.assertTrue(updated.is_complete)

    def test_mark_complete_invalid_id(self):
        """Test marking complete with invalid ID returns False."""
        result = self.service.mark_complete(999)
        self.assertFalse(result)

    def test_mark_incomplete_valid(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Complete me first")
        self.service.mark_complete(task.id)
        result = self.service.mark_incomplete(task.id)
        self.assertTrue(result)
        updated = self.service.get_task_by_id(task.id)
        self.assertFalse(updated.is_complete)

    def test_mark_incomplete_invalid_id(self):
        """Test marking incomplete with invalid ID returns False."""
        result = self.service.mark_incomplete(999)
        self.assertFalse(result)

    def test_has_tasks_empty(self):
        """Test has_tasks returns False when empty."""
        self.assertFalse(self.service.has_tasks())

    def test_has_tasks_with_tasks(self):
        """Test has_tasks returns True when tasks exist."""
        self.service.add_task("Test")
        self.assertTrue(self.service.has_tasks())


if __name__ == "__main__":
    unittest.main()
