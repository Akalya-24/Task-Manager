# Task-Manager
A Python-based Command Line Task Manager.
# Task Manager CLI

## Project Description
A simple command-line Task Manager built using Python. It allows users to add, view, complete, and delete tasks.

## Features
- Add new tasks
- List all tasks
- Mark tasks as completed
- Delete tasks
- Filter tasks by status
- Filter tasks by due date
- Store tasks in a JSON file

## Technologies Used
- Python
- Argparse
- JSON
- Pytest

## Installation

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in Command Prompt.
4. Install pytest:

```bash
python -m pip install pytest
```

## Usage

### Add a task
```bash
python task_manager.py add "Learn Python"
```

### List all tasks
```bash
python task_manager.py list
```

### Complete a task
```bash
python task_manager.py complete 1
```

### Delete a task
```bash
python task_manager.py delete 1
```

### Filter completed tasks
```bash
python task_manager.py list --status completed
```

### Add a task with a due date
```bash
python task_manager.py add "Submit report" --due 2026-12-10
```

### Filter tasks by due date
```bash
python task_manager.py list --due 2026-12-10
```

## Run Tests

```bash
python -m pytest -v
```

## Author
Created as part of a Python Internship Project.
