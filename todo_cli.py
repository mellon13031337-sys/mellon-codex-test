#!/usr/bin/env python3

import json
from pathlib import Path

TODO_FILE = Path(__file__).with_name("todos.json")


def load_todos() -> list[str]:
    if not TODO_FILE.exists():
        save_todos([])
        return []

    try:
        data = json.loads(TODO_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("Warning: todos.json is invalid. Starting with an empty list.")
        return []

    if not isinstance(data, list):
        print("Warning: todos.json format is invalid. Starting with an empty list.")
        return []

    return [str(item) for item in data]


def save_todos(todos: list[str]) -> None:
    TODO_FILE.write_text(json.dumps(todos, indent=2), encoding="utf-8")


def list_todos(todos: list[str]) -> None:
    if not todos:
        print("\nNo TODO items found.\n")
        return

    print("\nTODO Items:")
    for index, todo in enumerate(todos, start=1):
        print(f"{index}. {todo}")
    print()


def add_todo(todos: list[str]) -> None:
    item = input("Enter TODO item: ").strip()
    if not item:
        print("TODO item cannot be empty.\n")
        return

    todos.append(item)
    save_todos(todos)
    print("TODO item added.\n")


def remove_todo(todos: list[str]) -> None:
    if not todos:
        print("No TODO items to remove.\n")
        return

    list_todos(todos)
    choice = input("Enter number of TODO to remove: ").strip()

    if not choice.isdigit():
        print("Please enter a valid number.\n")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(todos):
        print("Invalid TODO number.\n")
        return

    removed = todos.pop(index)
    save_todos(todos)
    print(f"Removed: {removed}\n")


def show_menu() -> None:
    print("TODO CLI")
    print("1. List TODOs")
    print("2. Add TODO")
    print("3. Remove TODO")
    print("4. Exit")


def main() -> None:
    todos = load_todos()

    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            list_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            remove_todo(todos)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()
