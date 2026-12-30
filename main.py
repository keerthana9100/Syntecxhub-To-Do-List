"""Menu-driven command-line To-Do List Manager."""

from storage import load_tasks, save_tasks
from tasks import create_task, delete_task, mark_done

MENU = """
===== TO-DO LIST =====
1. Add task
2. View tasks
3. Mark task as done
4. Delete task
5. Exit"""


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for task in tasks:
        status = "x" if task["done"] else " "
        line = f"{task['id']}. [{status}] {task['title']}"
        if task["due"]:
            line += f" (due {task['due']})"
        if task["tags"]:
            line += " #" + " #".join(task["tags"])
        print(line)


def ask_id():
    text = input("Task ID: ").strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Task ID must be a whole number.") from None


def add_flow(tasks):
    title = input("Title: ")
    due = input("Due date YYYY-MM-DD (Enter to skip): ")
    tags = input("Tags, comma separated (Enter to skip): ")
    task = create_task(tasks, title, due, tags)
    save_tasks(tasks)
    print(f"Added task {task['id']}.")


def done_flow(tasks):
    show_tasks(tasks)
    if tasks:
        task = mark_done(tasks, ask_id())
        save_tasks(tasks)
        print(f"Completed: {task['title']}")


def delete_flow(tasks):
    show_tasks(tasks)
    if tasks:
        task = delete_task(tasks, ask_id())
        save_tasks(tasks)
        print(f"Deleted: {task['title']}")


def main():
    actions = {"1": add_flow, "2": show_tasks, "3": done_flow, "4": delete_flow}
    try:
        tasks = load_tasks()
        while True:
            print(MENU)
            choice = input("Choose (1-5): ").strip()
            if choice == "5":
                break
            if choice not in actions:
                print("Please enter a number from 1 to 5.")
                continue
            try:
                actions[choice](tasks)
            except ValueError as error:
                print(f"Error: {error}")
            except OSError as error:
                print(f"Could not save: {error}")
                tasks = load_tasks()
    except (KeyboardInterrupt, EOFError):
        print()
    except OSError as error:
        print(f"Could not read the task file: {error}")
    print("Goodbye!")


if __name__ == "__main__":
    main()
