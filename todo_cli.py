# Created by GitHub Copilot

import argparse
import json
import sys
from pathlib import Path


TODO_FILE = Path(__file__).with_name("todo.json")


def load_todos():
    if not TODO_FILE.exists():
        return []

    try:
        with TODO_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print("todo.json の形式が不正です。", file=sys.stderr)
        raise SystemExit(1)

    if not isinstance(data, list):
        print("todo.json の内容が不正です。", file=sys.stderr)
        raise SystemExit(1)

    return data


def save_todos(todos):
    with TODO_FILE.open("w", encoding="utf-8") as file:
        json.dump(todos, file, ensure_ascii=False, indent=2)


def next_todo_id(todos):
    if not todos:
        return 1
    return max(todo["id"] for todo in todos) + 1


def add_todo(title):
    todos = load_todos()
    todo = {
        "id": next_todo_id(todos),
        "title": title,
        "done": False,
    }
    todos.append(todo)
    save_todos(todos)
    print(f"追加: [{todo['id']}] {todo['title']}")


def list_todos():
    todos = load_todos()
    if not todos:
        print("Todo はありません。")
        return

    for todo in todos:
        status = "x" if todo["done"] else " "
        print(f"[{todo['id']}] [{status}] {todo['title']}")


def find_todo(todos, todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    return None


def mark_done(todo_id):
    todos = load_todos()
    todo = find_todo(todos, todo_id)
    if todo is None:
        print(f"id={todo_id} の Todo は見つかりません。", file=sys.stderr)
        raise SystemExit(1)

    todo["done"] = True
    save_todos(todos)
    print(f"完了: [{todo['id']}] {todo['title']}")


def delete_todo(todo_id):
    todos = load_todos()
    todo = find_todo(todos, todo_id)
    if todo is None:
        print(f"id={todo_id} の Todo は見つかりません。", file=sys.stderr)
        raise SystemExit(1)

    updated_todos = [item for item in todos if item["id"] != todo_id]
    save_todos(updated_todos)
    print(f"削除: [{todo['id']}] {todo['title']}")


def build_parser():
    parser = argparse.ArgumentParser(description="Todo を管理する CLI ツール")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Todo を追加する")
    add_parser.add_argument("title", help="追加する Todo の内容")

    subparsers.add_parser("list", help="Todo を一覧表示する")

    done_parser = subparsers.add_parser("done", help="Todo を完了にする")
    done_parser.add_argument("id", type=int, help="完了にする Todo の ID")

    delete_parser = subparsers.add_parser("delete", help="Todo を削除する")
    delete_parser.add_argument("id", type=int, help="削除する Todo の ID")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        add_todo(args.title)
        return

    if args.command == "list":
        list_todos()
        return

    if args.command == "done":
        mark_done(args.id)
        return

    if args.command == "delete":
        delete_todo(args.id)
        return

    parser.print_help()


if __name__ == "__main__":
    main()