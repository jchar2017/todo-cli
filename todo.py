# todo.py
# Simple To-Do CLI using JSON file storage

import argparse, json
from pathlib import Path

DATA_PATH = Path("tasks.json")

def load_tasks():
    if DATA_PATH.exists():
        return json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return []

def save_tasks(tasks):
    DATA_PATH.write_text(json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8")

def cmd_add(description):
    tasks = load_tasks()
    tasks.append({"description": description, "done": False})
    save_tasks(tasks)
    print(f"✅ Added: {description}")

def cmd_list():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Use: python todo.py add \"Task text\"")
        return
    for i, t in enumerate(tasks, start=1):
        mark = "✔" if t["done"] else "•"
        print(f"{i:>2}. {mark} {t['description']}")

def cmd_done(index):
    tasks = load_tasks()
    if not (1 <= index <= len(tasks)):
        print(f"Invalid index: {index}")
        return
    tasks[index - 1]["done"] = True
    save_tasks(tasks)
    print(f"✅ Marked done: {tasks[index - 1]['description']}")

def cmd_clear():
    save_tasks([])
    print("🧹 Cleared all tasks.")

def main():
    parser = argparse.ArgumentParser(description="Simple To-Do CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a task")
    add_p.add_argument("text", help="Task description")

    sub.add_parser("list", help="List tasks")

    done_p = sub.add_parser("done", help="Mark task done by index")
    done_p.add_argument("index", type=int)

    sub.add_parser("clear", help="Clear all tasks")

    args = parser.parse_args()
    if args.command == "add":
        cmd_add(args.text)
    elif args.command == "list":
        cmd_list()
    elif args.command == "done":
        cmd_done(args.index)
    elif args.command == "clear":
        cmd_clear()

if __name__ == "__main__":
    main()