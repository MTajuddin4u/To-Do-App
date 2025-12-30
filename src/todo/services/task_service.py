"""Task service for in-memory task storage and CRUD operations."""

from typing import List, Optional
from todo.models.task import Task


class TaskService:
    """In-memory task storage and management service."""

    def __init__(self):
        """Initialize TaskService with empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> Task:
        """
        Add a new task with auto-incremented ID.

        Args:
            description: Task description text

        Returns:
            Created Task object

        Raises:
            ValueError: If description is invalid
        """
        task = Task(task_id=self._next_id, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get a copy of all tasks.

        Returns:
            Copy of task list (prevents external modification)
        """
        return list(self._tasks)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: ID of task to find

        Returns:
            Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update a task's description.

        Args:
            task_id: ID of task to update
            new_description: New description text

        Returns:
            True if updated, False if task not found

        Raises:
            ValueError: If new description is invalid
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Validate new description
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty")

        if len(new_description.strip()) > 500:
            raise ValueError("Task description cannot exceed 500 characters")

        task.description = new_description.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of task to delete

        Returns:
            True if deleted, False if task not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: ID of task to mark complete

        Returns:
            True if updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.is_complete = True
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: ID of task to mark incomplete

        Returns:
            True if updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.is_complete = False
        return True

    def has_tasks(self) -> bool:
        """
        Check if any tasks exist.

        Returns:
            True if tasks exist, False otherwise
        """
        return len(self._tasks) > 0
