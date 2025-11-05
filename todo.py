#!/usr/bin/env python3
"""
Simple command-line To-Do Management Application
"""

import json
import os
import sys
from datetime import datetime
from typing import List, Dict, Optional


class TodoManager:
    """Manages to-do tasks with persistence."""

    def __init__(self, data_file: str = "todos.json"):
        """Initialize the TodoManager with a data file."""
        self.data_file = data_file
        self.todos: List[Dict] = []
        self.load_todos()

    def load_todos(self) -> None:
        """Load todos from the JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.todos = json.load(f)
            except json.JSONDecodeError:
                print(f"Warning: Could not parse {self.data_file}. Starting fresh.")
                self.todos = []
        else:
            self.todos = []

    def save_todos(self) -> None:
        """Save todos to the JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add_todo(self, task: str, priority: str = "medium") -> None:
        """Add a new to-do task."""
        todo = {
            "id": len(self.todos) + 1,
            "task": task,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().isoformat(),
            "completed_at": None
        }
        self.todos.append(todo)
        self.save_todos()
        print(f"✓ Added task #{todo['id']}: {task}")

    def list_todos(self, show_completed: bool = False) -> None:
        """List all to-do tasks."""
        if not self.todos:
            print("No tasks found. Add one with: python todo.py add <task>")
            return

        filtered_todos = self.todos if show_completed else [t for t in self.todos if not t['completed']]

        if not filtered_todos:
            print("No tasks to display.")
            return

        print("\n" + "=" * 70)
        print("TO-DO LIST")
        print("=" * 70)

        for todo in filtered_todos:
            status = "✓" if todo['completed'] else " "
            priority_symbol = {"high": "!!!", "medium": "!!", "low": "!"}
            priority_str = priority_symbol.get(todo['priority'], "!!")

            task_text = todo['task']
            if todo['completed']:
                task_text = f"\033[9m{task_text}\033[0m"  # Strikethrough

            print(f"[{status}] #{todo['id']} {priority_str} {task_text}")
            if todo['completed'] and todo['completed_at']:
                print(f"    Completed: {todo['completed_at'][:10]}")

        print("=" * 70 + "\n")

        pending = sum(1 for t in self.todos if not t['completed'])
        completed = sum(1 for t in self.todos if t['completed'])
        print(f"Total: {len(self.todos)} | Pending: {pending} | Completed: {completed}\n")

    def complete_todo(self, todo_id: int) -> None:
        """Mark a to-do task as completed."""
        for todo in self.todos:
            if todo['id'] == todo_id:
                if todo['completed']:
                    print(f"Task #{todo_id} is already completed.")
                else:
                    todo['completed'] = True
                    todo['completed_at'] = datetime.now().isoformat()
                    self.save_todos()
                    print(f"✓ Completed task #{todo_id}: {todo['task']}")
                return
        print(f"Task #{todo_id} not found.")

    def uncomplete_todo(self, todo_id: int) -> None:
        """Mark a completed task as pending again."""
        for todo in self.todos:
            if todo['id'] == todo_id:
                if not todo['completed']:
                    print(f"Task #{todo_id} is not completed yet.")
                else:
                    todo['completed'] = False
                    todo['completed_at'] = None
                    self.save_todos()
                    print(f"✓ Marked task #{todo_id} as pending: {todo['task']}")
                return
        print(f"Task #{todo_id} not found.")

    def delete_todo(self, todo_id: int) -> None:
        """Delete a to-do task."""
        for i, todo in enumerate(self.todos):
            if todo['id'] == todo_id:
                task_name = todo['task']
                self.todos.pop(i)
                self.save_todos()
                print(f"✓ Deleted task #{todo_id}: {task_name}")
                return
        print(f"Task #{todo_id} not found.")

    def clear_completed(self) -> None:
        """Remove all completed tasks."""
        completed_count = sum(1 for t in self.todos if t['completed'])
        self.todos = [t for t in self.todos if not t['completed']]
        self.save_todos()
        print(f"✓ Cleared {completed_count} completed task(s).")


def print_usage():
    """Print usage information."""
    print("""
To-Do Management Application

Usage:
    python todo.py add <task> [priority]     Add a new task (priority: low/medium/high)
    python todo.py list [--all]              List tasks (--all shows completed too)
    python todo.py complete <id>             Mark task as completed
    python todo.py uncomplete <id>           Mark task as pending
    python todo.py delete <id>               Delete a task
    python todo.py clear                     Clear all completed tasks

Examples:
    python todo.py add "Buy groceries" high
    python todo.py add "Call dentist"
    python todo.py list
    python todo.py complete 1
    python todo.py delete 2
""")


def main():
    """Main entry point for the application."""
    if len(sys.argv) < 2:
        print_usage()
        return

    manager = TodoManager()
    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a task description.")
            print("Usage: python todo.py add <task> [priority]")
            return
        task = sys.argv[2]
        priority = sys.argv[3].lower() if len(sys.argv) > 3 else "medium"
        if priority not in ["low", "medium", "high"]:
            print(f"Warning: Invalid priority '{priority}'. Using 'medium'.")
            priority = "medium"
        manager.add_todo(task, priority)

    elif command == "list":
        show_all = "--all" in sys.argv
        manager.list_todos(show_completed=show_all)

    elif command == "complete":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID.")
            print("Usage: python todo.py complete <id>")
            return
        try:
            todo_id = int(sys.argv[2])
            manager.complete_todo(todo_id)
        except ValueError:
            print("Error: Task ID must be a number.")

    elif command == "uncomplete":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID.")
            print("Usage: python todo.py uncomplete <id>")
            return
        try:
            todo_id = int(sys.argv[2])
            manager.uncomplete_todo(todo_id)
        except ValueError:
            print("Error: Task ID must be a number.")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID.")
            print("Usage: python todo.py delete <id>")
            return
        try:
            todo_id = int(sys.argv[2])
            manager.delete_todo(todo_id)
        except ValueError:
            print("Error: Task ID must be a number.")

    elif command == "clear":
        manager.clear_completed()

    else:
        print(f"Unknown command: {command}")
        print_usage()


if __name__ == "__main__":
    main()
