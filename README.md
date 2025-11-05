# To-Do Management Application

A simple, elegant command-line to-do list manager built with Python. Manage your tasks efficiently with persistent storage, priority levels, and an intuitive interface.

## Features

- **Add tasks** with optional priority levels (low, medium, high)
- **View tasks** with a clean, organized interface
- **Complete tasks** and track completion dates
- **Delete tasks** when no longer needed
- **Persistent storage** using JSON file format
- **Priority indicators** to highlight important tasks
- **Task statistics** showing pending and completed items
- **Clear completed tasks** to keep your list clean

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd testrepo
```

2. Make the script executable (optional):
```bash
chmod +x todo.py
```

## Usage

### Add a Task

Add a new task with optional priority (default is medium):

```bash
python todo.py add "Buy groceries"
python todo.py add "Call dentist" high
python todo.py add "Water plants" low
```

Priority levels: `low`, `medium`, `high`

### List Tasks

View all pending tasks:

```bash
python todo.py list
```

View all tasks including completed ones:

```bash
python todo.py list --all
```

### Complete a Task

Mark a task as completed by its ID:

```bash
python todo.py complete 1
```

### Uncomplete a Task

Mark a completed task as pending again:

```bash
python todo.py uncomplete 1
```

### Delete a Task

Permanently remove a task:

```bash
python todo.py delete 2
```

### Clear Completed Tasks

Remove all completed tasks from the list:

```bash
python todo.py clear
```

## Example Workflow

```bash
# Add some tasks
python todo.py add "Write project documentation" high
python todo.py add "Review pull requests" medium
python todo.py add "Update dependencies" low

# View your tasks
python todo.py list

# Complete a task
python todo.py complete 1

# View all tasks including completed
python todo.py list --all

# Clear completed tasks
python todo.py clear
```

## Data Storage

Tasks are stored in `todos.json` in the same directory as the script. This file is automatically created on first use and updated whenever tasks are modified.

## Task Structure

Each task contains:
- **ID**: Unique identifier
- **Task**: Description of the task
- **Priority**: low, medium, or high
- **Completed**: Boolean status
- **Created At**: Timestamp when task was created
- **Completed At**: Timestamp when task was completed (if applicable)

## Display Format

```
======================================================================
TO-DO LIST
======================================================================
[ ] #1 !!! Write project documentation
[ ] #2 !! Review pull requests
[✓] #3 ! Update dependencies
    Completed: 2025-11-05
======================================================================

Total: 3 | Pending: 2 | Completed: 1
```

Legend:
- `[ ]` = Pending task
- `[✓]` = Completed task
- `!!!` = High priority
- `!!` = Medium priority
- `!` = Low priority

## Contributing

Feel free to submit issues or pull requests to improve this application.

## License

MIT License - feel free to use and modify as needed.
