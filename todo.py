import json
import sys
from pathlib import Path

from todo_core import add_task, list_tasks, mark_done, clear_done


TASKS_FILE = Path("tasks.json")


def load_tasks():
    if TASKS_FILE.exists():
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def print_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    for task in tasks:
        status = "x" if task["done"] else " "
        print(f'{task["id"]}. [{status}] {task["title"]}')


def main():
    tasks = load_tasks()

    if len(sys.argv) < 2:
        print("Usage:")
        print('  python todo.py add "task title"')
        print("  python todo.py list")
        print("  python todo.py done TASK_ID")
        print("  python todo.py clear")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a task title.")
            return

        title = sys.argv[2]
        tasks = add_task(tasks, title)
        save_tasks(tasks)
        print(f"Added: {title}")

    elif command == "list":
        tasks = list_tasks(tasks)
        print_tasks(tasks)

    elif command == "done":
        if len(sys.argv) < 3:
            print("Error: Please provide a task id.")
            return

        task_id = int(sys.argv[2])
        tasks = mark_done(tasks, task_id)
        save_tasks(tasks)
        print(f"Marked task {task_id} as done.")

    elif command == "clear":
        tasks = clear_done(tasks)
        save_tasks(tasks)
        print("Cleared completed tasks.")

    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
