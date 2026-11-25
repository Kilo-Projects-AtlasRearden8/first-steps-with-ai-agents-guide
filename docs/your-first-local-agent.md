# Your First Local Agent

This chapter walks you through running your first AI agent on your own computer. No API keys, no cloud accounts, nothing leaves your machine.

## What we'll build

A tiny local agent that can:
- Read a list of tasks from a file
- Mark tasks as done
- Report progress

It's intentionally small so you can see every step and understand how the pieces fit together.

## Prerequisites

You need Python installed. Most Macs and Linux computers already have it. Windows users can download it from python.org.

Check that Python is available:

```bash
python3 --version
```

If you see a version number (like `3.10` or `3.11`), you're ready.

## Step 1: Get the example files

Create a folder for your first agent:

```bash
mkdir my-first-agent
cd my-first-agent
```

Save the agent script below as `agent.py` in that folder.

## Step 2: The agent script

Here is `agent.py`. It runs entirely offline and demonstrates the agent loop: **plan → act → observe → repeat**.

```python
#!/usr/bin/env python3
"""A tiny local agent demonstrating plan-act-observe with local tools."""

import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    """Read the task list from disk."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Write the task list back to disk."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def list_tools():
    """Return what this agent can do (its MCP-like capability list)."""
    return [
        {"name": "list_tasks", "description": "Show all tasks and their status"},
        {"name": "mark_done", "description": "Mark a task as done by number"},
        {"name": "add_task", "description": "Add a new task to the list"},
    ]


def call_tool(name, args, tasks):
    """Run a tool and return the result plus the updated task list."""
    if name == "list_tasks":
        if not tasks:
            return "No tasks yet.", tasks
        lines = []
        for i, t in enumerate(tasks, 1):
            status = "[x]" if t.get("done") else "[ ]"
            lines.append(f"{i}. {status} {t['text']}")
        return "\n".join(lines), tasks

    if name == "mark_done":
        number = args.get("number")
        if number is None or number < 1 or number > len(tasks):
            return f"Couldn't find task #{number}.", tasks
        tasks[number - 1]["done"] = True
        save_tasks(tasks)
        return f"Marked task #{number} as done: {tasks[number - 1]['text']}", tasks

    if name == "add_task":
        text = args.get("text", "").strip()
        if not text:
            return "Task text is empty. Nothing added.", tasks
        tasks.append({"text": text, "done": False})
        save_tasks(tasks)
        return f"Added task: {text}", tasks

    return f"Unknown tool: {name}", tasks


def run_agent(user_request, tasks):
    """The agent loop: plan, act, observe, repeat."""
    print(f"You asked: {user_request}\n")
    print("Available tools:")
    for tool in list_tools():
        print(f"  - {tool['name']}: {tool['description']}")
    print()

    # Simple planner: look for keywords to decide what to do.
    request = user_request.lower()
    max_steps = 5
    step = 0

    while step < max_steps:
        step += 1
        print(f"--- Step {step} ---")

        # PLAN: decide which tool to use
        if "add" in request or "new task" in request:
            # Extract text after "add"
            text = user_request
            for word in ["add", "new task"]:
                text = text.replace(word, "", 1)
            text = text.strip(" :.-")
            tool_name = "add_task"
            args = {"text": text}

        elif "done" in request or "finish" in request or "complete" in request:
            # Try to find a task number
            import re
            match = re.search(r"#?(\d+)", user_request)
            number = int(match.group(1)) if match else None
            tool_name = "mark_done"
            args = {"number": number} if number else {}

        elif "list" in request or "show" in request or "status" in request:
            tool_name = "list_tasks"
            args = {}

        else:
            print("I'm not sure which tool to use. Try: list tasks, add a task, or mark task #1 done.")
            break

        # ACT: call the tool
        result, tasks = call_tool(tool_name, args, tasks)

        # OBSERVE: show the result
        print(result)
        print()

        # After one action, stop for this simple demo
        break

    print("Agent finished.")
    return tasks


def main():
    # Start with a sample task list if none exists
    if not os.path.exists(TASKS_FILE):
        save_tasks([
            {"text": "Read the MCP guide", "done": False},
            {"text": "Run your first local agent", "done": False},
        ])

    tasks = load_tasks()

    print("Welcome to your first local agent!")
    print("=" * 40)
    print("Current tasks:")
    result, _ = call_tool("list_tasks", {}, tasks)
    print(result)
    print()

    while True:
        user_request = input("What would you like to do? (or 'quit'): ").strip()
        if user_request.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if not user_request:
            continue
        tasks = run_agent(user_request, tasks)
        print()


if __name__ == "__main__":
    main()
```

## Step 3: Run it

```bash
python3 agent.py
```

You'll see your current tasks. Try these commands:

- `list tasks` — see what's on your list
- `add task buy groceries` — add a new task
- `mark task #1 done` — mark the first task as done
- `quit` — exit

## What just happened

1. You gave the agent a request in plain English.
2. The agent **planned** which tool to use based on your words.
3. The agent **acted** by calling that tool (adding, marking, or listing tasks).
4. The agent **observed** the result and showed it to you.
5. Everything stayed on your computer — no data sent anywhere.

## What this teaches you about agents and MCP

This example is tiny, but it shows the same pattern real agents use:

- **Tools are discoverable** (`list_tools` is like MCP asking "what can you do?")
- **Tools have names and inputs** (`call_tool` runs a named tool with arguments)
- **The agent decides the sequence** (plan → act → observe)
- **State is saved** (tasks.json is your agent's memory)

A real MCP setup works the same way, except the tools live in separate programs that speak the MCP standard, and your agent can connect to many of them at once.

## Try it yourself

1. Add three tasks of your own.
2. Mark one as done.
3. List the tasks again to confirm.
4. Quit and restart — notice your tasks are still there (saved to `tasks.json`).

## Next steps

Once you're comfortable with this local agent, you can:
- Connect it to real tools (web search, email, calendar) through MCP servers
- Try an MCP client like Claude Desktop or Cursor with a local MCP server
- Build agents that help with your specific work or hobbies

---

Credit: Asdale Dynamics, LLC. License: MIT. Copyright (c) 2026 Asdale Dynamics, LLC.
