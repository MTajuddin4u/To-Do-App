"""CLI menu and application loop for Phase I Todo application."""

from typing import Optional
from todo.services.task_service import TaskService


class Application:
    """Main application class for CLI todo list."""

    def __init__(self):
        """Initialize Application with TaskService."""
        self.service = TaskService()

    def run(self) -> None:
        """Run the main application loop."""
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            self.handle_choice(choice)

    def display_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "=" * 40)
        print("          TODO LIST MENU")
        print("=" * 40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Mark Incomplete")
        print("0. Exit")
        print("=" * 40)

    def get_user_choice(self) -> Optional[int]:
        """
        Get and validate user's menu choice.

        Returns:
            Integer choice if valid, None to exit
        """
        try:
            choice = input("\nEnter your choice (0-6): ").strip()
            if not choice:
                print("Error: Please enter a number.")
                return None
            return int(choice)
        except ValueError:
            print("Error: Please enter a valid number.")
            return None

    def handle_choice(self, choice: Optional[int]) -> None:
        """
        Handle user's menu choice.

        Args:
            choice: User's selected menu option
        """
        if choice is None:
            return

        handlers = {
            1: self.handle_add_task,
            2: self.handle_view_tasks,
            3: self.handle_update_task,
            4: self.handle_delete_task,
            5: self.handle_mark_complete,
            6: self.handle_mark_incomplete,
            0: self.handle_exit,
        }

        if choice in handlers:
            handlers[choice]()
        else:
            self.display_error(f"Invalid choice: {choice}. Please enter a number between 0 and 6.")

    def handle_add_task(self) -> None:
        """Handle adding a new task."""
        print("\n--- Add Task ---")
        description = input("Enter task description: ").strip()

        if not description:
            self.display_error("Task description cannot be empty.")
            return

        try:
            task = self.service.add_task(description)
            print(f"Success! Task added with ID: {task.id}")
        except ValueError as e:
            self.display_error(str(e))

    def handle_view_tasks(self) -> None:
        """Handle viewing all tasks."""
        print("\n--- View Tasks ---")

        if not self.service.has_tasks():
            print("No tasks exist.")
            return

        tasks = self.service.get_all_tasks()
        print(f"\nTotal tasks: {len(tasks)}\n")
        print("-" * 60)
        print(f"{'ID':<6} {'Description':<36} {'Status':<10}")
        print("-" * 60)

        for task in tasks:
            status = "Complete" if task.is_complete else "Incomplete"
            print(f"{task.id:<6} {task.description[:35]:<36} {status:<10}")

        print("-" * 60)

    def handle_update_task(self) -> None:
        """Handle updating a task's description."""
        print("\n--- Update Task ---")

        if not self.service.has_tasks():
            print("No tasks exist to update.")
            return

        task_id = self._get_task_id()
        if task_id is None:
            return

        new_description = input("Enter new description: ").strip()

        if not new_description:
            self.display_error("Task description cannot be empty.")
            return

        try:
            if self.service.update_task(task_id, new_description):
                print(f"Success! Task {task_id} updated.")
            else:
                self.display_error(f"Task with ID {task_id} not found.")
        except ValueError as e:
            self.display_error(str(e))

    def handle_delete_task(self) -> None:
        """Handle deleting a task."""
        print("\n--- Delete Task ---")

        if not self.service.has_tasks():
            print("No tasks exist to delete.")
            return

        task_id = self._get_task_id()
        if task_id is None:
            return

        # Confirm deletion
        confirm = input(f"Delete task {task_id}? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Deletion cancelled.")
            return

        if self.service.delete_task(task_id):
            print(f"Success! Task {task_id} deleted.")
        else:
            self.display_error(f"Task with ID {task_id} not found.")

    def handle_mark_complete(self) -> None:
        """Handle marking a task as complete."""
        self._handle_mark_status(complete=True)

    def handle_mark_incomplete(self) -> None:
        """Handle marking a task as incomplete."""
        self._handle_mark_status(complete=False)

    def _handle_mark_status(self, complete: bool) -> None:
        """
        Handle marking a task's completion status.

        Args:
            complete: True to mark complete, False to mark incomplete
        """
        action = "Complete" if complete else "Incomplete"
        print(f"\n--- Mark Task as {action} ---")

        if not self.service.has_tasks():
            print("No tasks exist to update.")
            return

        task_id = self._get_task_id()
        if task_id is None:
            return

        task = self.service.get_task_by_id(task_id)
        if task is None:
            self.display_error(f"Task with ID {task_id} not found.")
            return

        if complete:
            if self.service.mark_complete(task_id):
                print(f"Success! Task {task_id} marked as complete.")
        else:
            if self.service.mark_incomplete(task_id):
                print(f"Success! Task {task_id} marked as incomplete.")

    def handle_exit(self) -> None:
        """Handle application exit."""
        print("\nExiting Todo List. Goodbye!")
        exit(0)

    def _get_task_id(self) -> Optional[int]:
        """
        Prompt user for task ID with validation.

        Returns:
            Integer ID if valid, None otherwise
        """
        try:
            task_id = input("Enter task ID: ").strip()
            if not task_id:
                self.display_error("Task ID is required.")
                return None
            return int(task_id)
        except ValueError:
            self.display_error("Please enter a valid task ID (number).")
            return None

    def display_error(self, message: str) -> None:
        """
        Display an error message to the user.

        Args:
            message: Error message to display
        """
        print(f"\nError: {message}")


def main():
    """Entry point for the application."""
    app = Application()
    app.run()


if __name__ == "__main__":
    main()
