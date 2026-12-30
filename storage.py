"""Reading and writing the task file."""

import json
import os
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks(path=DATA_FILE):
    """Return saved tasks. A missing file means there are none yet."""
    try:
        with open(path, encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, UnicodeDecodeError):
        # Keep the damaged file so the next save does not overwrite it.
        backup = Path(f"{path}.bak")
        os.replace(path, backup)
        print(f"Warning: task file was damaged. Moved it to {backup.name}.")
        return []
    return tasks


def save_tasks(tasks, path=DATA_FILE):
    """Write to a temporary file first, so a crash cannot leave half a file."""
    temp = Path(f"{path}.tmp")
    with open(temp, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)
    os.replace(temp, path)
