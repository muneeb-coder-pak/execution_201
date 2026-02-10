Below is a **complete, ready‑to‑run example** of a tiny “To‑Do List” mini‑app written in plain Python.  
It runs in a terminal/command‑prompt, lets the user **add**, **remove**, and **view** tasks, and demonstrates the basic structure you’d use for many small utilities.

---

## 1. How the app works (quick overview)

| Feature | What it does |
|---------|--------------|
| **Task storage** | A simple Python list (`self.tasks`) holds the strings entered by the user. |
| **Add a task** | `add_task(task)` appends a new string to the list. |
| **Remove a task** | `remove_task(index)` deletes the item at the given 1‑based position (with validation). |
| **View tasks** | `view_tasks()` prints the current list, numbered for easy reference. |
| **Main loop** | A `while True` menu repeatedly asks the user what they want to do until they choose “Exit”. |

Because everything is kept in memory, the app is **stateless** – when you quit, the list disappears. (You could easily extend it to read/write a file if you need persistence.)

---

## 2. Full source code

Copy the whole block into a file called `todo_app.py` (or any name you like) and run it with `python todo_app.py`.

```python
#!/usr/bin/env python3
"""
Mini To‑Do List app (terminal version)

Features:
- Add a task
- Remove a task by its number
- View all tasks
- Simple text‑based menu
"""

class ToDoList:
    """Container for the list of tasks and the operations on it."""
    def __init__(self):
        self.tasks = []

    def add_task(self, task: str) -> None:
        """Add a new task to the list."""
        task = task.strip()
        if task:
            self.tasks.append(task)
            print(f"✅ Task added: '{task}'")
        else:
            print("⚠️  Cannot add an empty task.")

    def remove_task(self, task_number: str) -> None:
        """Remove a task by its 1‑based index."""
        try:
            idx = int(task_number) - 1
            if 0 <= idx < len(self.tasks):
                removed = self.tasks.pop(idx)
                print(f"🗑️  Removed task: '{removed}'")
            else:
                print("❌ Invalid task number – out of range.")
        except ValueError:
            print("❌ Please enter a numeric task number.")

    def view_tasks(self) -> None:
        """Print all current tasks."""
        if not self.tasks:
            print("📭 No tasks – your list is empty.")
        else:
            print("\n📝 Your To‑Do List:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"  {i}. {task}")
            print()  # blank line after the list


def main() -> None:
    """Main interactive loop."""
    todo = ToDoList()

    menu = """
=== Mini To‑Do List ===
1️⃣  Add a task
2️⃣  Remove a task
3️⃣  View all tasks
4️⃣  Exit
Choose an option (1‑4): """
    while True:
        choice = input(menu).strip()

        if choice == "1":
            task = input("🖊️  Enter the new task: ")
            todo.add_task(task)

        elif choice == "2":
            if not todo.tasks:
                print("📭 Nothing to remove – the list is empty.")
                continue
            todo.view_tasks()
            num = input("🔢 Enter the number of the task to remove: ")
            todo.remove_task(num)

        elif choice == "3":
            todo.view_tasks()

        elif choice == "4":
            print("👋 Bye! Thanks for using the mini app.")
            break

        else:
            print("❓ Invalid option – please type 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
```

---

## 3. Running the app

1. **Save** the code above to a file, e.g. `todo_app.py`.
2. Open a terminal (Command Prompt, PowerShell, Bash, …).
3. Navigate to the folder containing the file.
4. Run:

```bash
python todo_app.py
```

*(If you have both Python 2 and Python 3 installed, you may need `python3 todo_app.py`.)*

You’ll see a menu like:

```
=== Mini To‑Do List ===
1️⃣  Add a task
2️⃣  Remove a task
3️⃣  View all tasks
4️⃣  Exit
Choose an option (1‑4):
```

Enter the number of the action you want, follow the prompts, and enjoy the tiny app!

---

## 4. Extending the mini‑app (optional ideas)

| Idea | How to implement (brief) |
|------|--------------------------|
| **Persist tasks between runs** | Write `self.tasks` to a JSON or plain‑text file on exit, and load it at startup (`json.dump` / `json.load`). |
| **Command‑line arguments** | Use `argparse` to allow adding a task directly from the shell (`python todo_app.py --add "Buy milk"`). |
| **GUI version** | Swap the console UI for `tkinter` (built‑in) or `PySimpleGUI` for a windowed interface. |
| **Web version** | Wrap the logic in a Flask (or FastAPI) app and expose routes like `/add`, `/remove`, `/list`. |
| **Due dates / priorities** | Change each task from a plain string to a dictionary (`{'text': ..., 'due': ..., 'priority': ...}`) and adjust the display logic. |

All of those extensions build on the same core class (`ToDoList`), so you can keep the business logic unchanged while swapping out the user‑interface layer.

---

### TL;DR

- Copy the code block into a `.py` file.
- Run it with Python.
- Use the menu to add, remove, or view tasks.

That’s a **complete mini‑app** you can run today and expand later as you wish. Happy coding!