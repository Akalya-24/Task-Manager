
import argparse
import json
from datetime import date
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    try:
        with open(TASKS_FILE, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(title, due_date=None):
    tasks = load_tasks()

    task_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": task_id,
        "title": title,
        "status": "pending",
        "due_date": due_date
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully! ID: {task_id}")


def list_tasks(status=None, due_date=None):
    tasks = load_tasks()

    if status:
        tasks = [t for t in tasks if t["status"] == status]

    if due_date:
        tasks = [t for t in tasks if t["due_date"] == due_date]

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f"ID: {task['id']} | "
            f"Task: {task['title']} | "
            f"Status: {task['status']} | "
            f"Due: {task['due_date'] or 'Not set'}"
        )


def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task not found.")


def delete_task(task_id):
    tasks = load_tasks()
    updated_tasks = [t for t in tasks if t["id"] != task_id]

    if len(updated_tasks) == len(tasks):
        print("Task not found.")
        return

    save_tasks(updated_tasks)
    print("Task deleted successfully!")


def valid_date(value):
    try:
        date.fromisoformat(value)
        return value
    except ValueError:
        raise argparse.ArgumentTypeError(
            "Date must be in YYYY-MM-DD format."
        )


def main():
    parser = argparse.ArgumentParser(
        description="Command-Line Task Manager"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("--due", type=valid_date)

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument(
        "--status",
        choices=["pending", "completed"]
    )
    list_parser.add_argument("--due", type=valid_date)

    complete_parser = subparsers.add_parser("complete")
    complete_parser.add_argument("id", type=int)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title, args.due)

    elif args.command == "list":
        list_tasks(args.status, args.due)

    elif args.command == "complete":
        complete_task(args.id)

    elif args.command == "delete":
        delete_task(args.id)


if __name__ == "__main__":
    main()
