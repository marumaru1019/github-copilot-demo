# Created by GitHub Copilot
import argparse
import json
import sys
from pathlib import Path
from typing import Any


TODO_FILE = Path(__file__).resolve().parent / "todo.json"


class TodoCliError(Exception):
    """Represents user-facing errors for the Todo CLI."""


def load_data() -> dict[str, list[dict[str, Any]]]:
    if not TODO_FILE.exists():
        initial_data = {"tasks": []}
        save_data(initial_data)
        return initial_data

    try:
        with TODO_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise TodoCliError("todo.json is invalid JSON.") from error
    except OSError as error:
        raise TodoCliError(f"Failed to read {TODO_FILE.name}.") from error

    if not isinstance(data, dict) or "tasks" not in data or not isinstance(data["tasks"], list):
        raise TodoCliError("todo.json has an invalid structure.")

    return data


def save_data(data: dict[str, list[dict[str, Any]]]) -> None:
    try:
        with TODO_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
    except OSError as error:
        raise TodoCliError(f"Failed to write {TODO_FILE.name}.") from error


def get_next_id(tasks: list[dict[str, Any]]) -> int:
    return max((task.get("id", 0) for task in tasks), default=0) + 1


def add_task(title: str) -> None:
    clean_title = title.strip()
    if not clean_title:
        raise TodoCliError("Task title cannot be empty.")

    data = load_data()
    tasks = data["tasks"]
    task = {"id": get_next_id(tasks), "title": clean_title, "done": False}
    tasks.append(task)
    save_data(data)
    print(f"Added task: {task['id']} - {task['title']}")


def list_tasks() -> None:
    data = load_data()
    tasks = sorted(data["tasks"], key=lambda task: task.get("id", 0))

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "x" if task.get("done") else " "
        print(f"[{status}] {task.get('id')}: {task.get('title', '')}")


def mark_done(task_id: int) -> None:
    data = load_data()
    tasks = data["tasks"]

    for task in tasks:
        if task.get("id") == task_id:
            if task.get("done"):
                print(f"Task {task_id} is already done.")
                return

            task["done"] = True
            save_data(data)
            print(f"Marked task {task_id} as done.")
            return

    raise TodoCliError(f"Task ID {task_id} was not found.")


def delete_task(task_id: int) -> None:
    data = load_data()
    tasks = data["tasks"]

    for index, task in enumerate(tasks):
        if task.get("id") == task_id:
            removed_task = tasks.pop(index)
            save_data(data)
            print(f"Deleted task: {removed_task.get('id')} - {removed_task.get('title', '')}")
            return

    raise TodoCliError(f"Task ID {task_id} was not found.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple Todo management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")

    subparsers.add_parser("list", help="Show all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="ID of the task")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="ID of the task")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            add_task(args.title)
        elif args.command == "list":
            list_tasks()
        elif args.command == "done":
            mark_done(args.id)
        elif args.command == "delete":
            delete_task(args.id)
    except TodoCliError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())