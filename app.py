"""Web version of the To-Do List Manager, built with Streamlit."""

import streamlit as st

from storage import load_tasks, save_tasks
from tasks import create_task, delete_task, mark_done

st.set_page_config(page_title="To-Do List Manager")
st.title("To-Do List Manager")

tasks = load_tasks()

with st.form("add_task", clear_on_submit=True):
    title = st.text_input("Task")
    due = st.date_input("Due date (optional)", value=None)
    tags = st.text_input("Tags, comma separated (optional)")
    if st.form_submit_button("Add task"):
        try:
            create_task(tasks, title, due.isoformat() if due else None, tags)
            save_tasks(tasks)
        except ValueError as error:
            st.error(str(error))

view = st.radio("Show", ["All", "Active", "Done"], horizontal=True)
shown = [t for t in tasks if view == "All" or t["done"] == (view == "Done")]

if not shown:
    st.info("No tasks here yet.")

for task in shown:
    with st.container(border=True):
        info, done_col, delete_col = st.columns([4, 1, 1])
        info.text(("[x] " if task["done"] else "[ ] ") + task["title"])
        details = [f"Due {task['due']}"] if task["due"] else []
        details += [f"#{tag}" for tag in task["tags"]]
        if details:
            info.text("  ".join(details))
        if done_col.button("Done", key=f"done{task['id']}", disabled=task["done"]):
            mark_done(tasks, task["id"])
            save_tasks(tasks)
            st.rerun()
        if delete_col.button("Delete", key=f"delete{task['id']}"):
            delete_task(tasks, task["id"])
            save_tasks(tasks)
            st.rerun()
