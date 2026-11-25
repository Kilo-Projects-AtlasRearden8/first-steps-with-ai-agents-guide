#!/usr/bin/env python3
"""A tiny local agent demonstrating plan-act-observe with local tools.

Run: python3 agent.py
Try: list tasks, add task buy groceries, mark task #1 done, quit
"""

import json
import os
import re

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def list_tools():
    return [
        {"name": "list_tasks", "description": "Show all tasks and status"},
        {"name": "mark_done", "description": "Mark a task as done by number"},
        {"name": "add_task", "description": "Add a new task"},
    ]


def call_tool(name, args, tasks):
    if name == "list_tasks":
        if not tasks:
            return "No tasks yet.", tasks
        lines = [
            f"{i}. {'[x]' if t.get('done') else '[ ]'} {t['text']}"
            for i, t in enumerate(tasks, 1)
        ]
        return "\n".join(lines), tasks

    if name == "mark_done":
        n = args.get("number")
        if n is None or n < 1 or n > len(tasks):
            return f"Couldn't find task #{n}.", tasks
        tasks[n - 1]["done"] = True
        save_tasks(tasks)
        return f"Marked task #{n} as done: {tasks[n - 1]['text']}", tasks

    if name == "add_task":
        text = args.get("text", "").strip()
        if not text:
            return "Task text is empty.", tasks
        tasks.append({"text": text, "done": False})
        save_tasks(tasks)
        return f"Added task: {text}", tasks

    return f"Unknown tool: {name}", tasks


def run_agent(user_request, tasks):
    print(f"You asked: {user_request}\n")
    print("Available tools:")
    for t in list_tools():
        print(f"  - {t['name']}: {t['description']}")
    print()

    req = user_request.lower()
    step = 0
    while step < 5:
        step += 1
        print(f"--- Step {step} ---")
        if "add" in req or "new task" in req:
            text = user_request
            for w in ["add", "new task"]:
                text = text.replace(w, "", 1)
            result, tasks = call_tool("add_task", {"text": text.strip(" :.-")}, tasks)
        elif "done" in req or "finish" in req or "complete" in req:
            m = re.search(r"#?(\d+)", user_request)
            n = int(m.group(1)) if m else None
            result, tasks = call_tool("mark_done", {"number": n} if n else {}, tasks)
        elif "list" in req or "show" in req or "status" in req:
            result, tasks = call_tool("list_tasks", {}, tasks)
        else:
            print("Try: list tasks, add a task, or mark task #1 done.")
            break
        print(result + "\n")
        break
    print("Agent finished.")
    return tasks


def main():
    if not os.path.exists(TASKS_FILE):
        save_tasks([
            {"text": "Read the MCP guide", "done": False},
            {"text": "Run your first local agent", "done": False},
        ])
    tasks = load_tasks()
    print("Welcome to your first local agent!")
    print("=" * 40)
    result, _ = call_tool("list_tasks", {}, tasks)
    print(result + "\n")
    while True:
        u = input("What would you like to do? (or 'quit'): ").strip()
        if u.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if not u:
            continue
        tasks = run_agent(u, tasks)
        print()


if __name__ == "__main__":
    main()
