#!/usr/bin/env python3
"""
Todo Application - Phase I
A command-line Todo application that allows a user to manage tasks in memory.
"""

class Task:
    """
    Represents a Todo task with id, title, description, and completion status.
    """
    def __init__(self, task_id, title, description="", completed=False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title}"


class TodoApp:
    """
    Main Todo application class that manages tasks in memory.
    """
    def __init__(self):
        self.tasks = {}  # Dictionary to store tasks with ID as key
        self.next_id = 1  # Auto-increment ID counter

    def add_task(self, title, description=""):
        """
        Add a new task to the in-memory storage.

        Args:
            title (str): The title of the task (required)
            description (str): The description of the task (optional)

        Returns:
            Task: The newly created task object
        """
        task = Task(self.next_id, title, description, False)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def view_tasks(self):
        """
        Display all tasks with their ID, title, and completion status.

        Returns:
            list: List of all task objects
        """
        if not self.tasks:
            print("No tasks available.")
            return []

        print("Current Tasks:")
        for task in self.tasks.values():
            print(task)
        return list(self.tasks.values())

    def update_task(self, task_id, title=None, description=None):
        """
        Update title or description of a task by its ID.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if the task was updated, False if task ID does not exist
        """
        if task_id not in self.tasks:
            print(f"Error: Task with ID {task_id} does not exist.")
            return False

        task = self.tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id):
        """
        Remove a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if task ID does not exist
        """
        if task_id not in self.tasks:
            print(f"Error: Task with ID {task_id} does not exist.")
            return False

        del self.tasks[task_id]
        print(f"Task with ID {task_id} has been deleted.")
        return True

    def mark_complete(self, task_id):
        """
        Toggle completion status of a task by its ID.

        Args:
            task_id (int): The ID of the task to mark as complete/incomplete

        Returns:
            bool: True if the task status was updated, False if task ID does not exist
        """
        if task_id not in self.tasks:
            print(f"Error: Task with ID {task_id} does not exist.")
            return False

        task = self.tasks[task_id]
        task.completed = not task.completed
        status = "completed" if task.completed else "incomplete"
        print(f"Task '{task.title}' is now marked as {status}.")
        return True

def main():
    """
    Main function to run the CLI interface
    """
    app = TodoApp()

    while True:
        print("\n--- Todo Application ---")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("Title is required!")
                continue
            description = input("Enter task description (optional): ").strip()
            task = app.add_task(title, description)
            print(f"Task added with ID: {task.id}")

        elif choice == "2":
            app.view_tasks()

        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to update: "))
                title = input("Enter new title (leave blank to keep current): ").strip()
                description = input("Enter new description (leave blank to keep current): ").strip()

                # Prepare updates (None means no update for that field)
                new_title = title if title else None
                new_description = description if description else None

                app.update_task(task_id, new_title, new_description)
            except ValueError:
                print("Please enter a valid task ID (number).")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: "))
                app.delete_task(task_id)
            except ValueError:
                print("Please enter a valid task ID (number).")

        elif choice == "5":
            try:
                task_id = int(input("Enter task ID to mark complete/incomplete: "))
                app.mark_complete(task_id)
            except ValueError:
                print("Please enter a valid task ID (number).")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1-6.")


if __name__ == "__main__":
    main()