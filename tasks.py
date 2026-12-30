"""Task logic. No input(), print() or file access here."""

from datetime import date


def create_task(tasks, title, due=None, tags=None):
    """Add a new task to the list and return it."""
    title = title.strip()
    if not title:
        raise ValueError("Title cannot be empty.")
    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "done": False,
        "due": parse_due(due),
        "tags": parse_tags(tags),
    }
    tasks.append(task)
    return task


def parse_due(text):
    """Return a YYYY-MM-DD string, or None if no date was given."""
    text = (text or "").strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text).isoformat()
    except ValueError:
        raise ValueError("Use a real date in YYYY-MM-DD format.") from None


def parse_tags(text):
    """Turn 'work, urgent' into ['work', 'urgent']."""
    return [tag.strip().lower() for tag in (text or "").split(",") if tag.strip()]


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"No task with ID {task_id}.")


def mark_done(tasks, task_id):
    task = find_task(tasks, task_id)
    task["done"] = True
    return task


def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task
