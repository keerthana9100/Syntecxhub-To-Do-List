# To-Do List Manager

A to-do list written in Python, with a command-line version and a web version. Built for the Syntecxhub Python Programming internship, Week 1.

## Features
- Add, view, delete and mark tasks as done
- Optional due dates and tags
- Tasks are saved to `tasks.json`
- Handles invalid input and a damaged task file

## Run the command-line version

    python main.py

## Run the web version

    pip install -r requirements.txt
    streamlit run app.py

## Files
| File | Purpose |
|---|---|
| `main.py` | Command-line menu |
| `app.py` | Web interface (Streamlit) |
| `tasks.py` | Task logic |
| `storage.py` | Reading and writing the JSON file |

## Note
On a hosted demo, all visitors share one task list, and it can reset when the app restarts.
