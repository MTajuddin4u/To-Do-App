"""Task data model for Phase I Todo application."""

class Task:
    """Represents a todo item with ID, description, and completion status."""

    def __init__(self, task_id: int, description: str, is_complete: bool = False):
        """
        Initialize a Task.

        Args:
            task_id: Unique identifier for the task
            description: Task text content (1-500 characters)
            is_complete: Completion status (defaults to False)

        Raises:
            ValueError: If description is empty or exceeds 500 characters
        """
        self.id = task_id
        self.is_complete = is_complete

        # Validate description
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        self.description = description.strip()

        if len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")

    def to_dict(self) -> dict:
        """
        Convert Task to dictionary for display formatting.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "is_complete": self.is_complete,
        }

    def __repr__(self) -> str:
        """String representation for debugging."""
        status = "✓" if self.is_complete else "✗"
        return f"Task({self.id}: '{self.description}' [{status}])"
