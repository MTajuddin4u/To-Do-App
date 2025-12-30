"""Entry point for Phase I Todo Console Application."""

from todo.cli.menu import Application


def main():
    """Run the Todo application."""
    app = Application()
    app.run()


if __name__ == "__main__":
    main()
