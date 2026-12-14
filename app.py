"""
Modern To-Do List (Flask)
-------------------------
Run:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000 in your browser.

Tasks are saved to todo_tasks.json beside this file.
"""
# gtgtgtg/
import json
import uuid
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for

APP_DIR = Path(__file__).resolve().parent
DATA_FILE = APP_DIR / "todo_tasks.json"
FILTERS = ("All", "Pending", "Completed")

app = Flask(__name__)
app.secret_key = "change-this-secret-key"  # needed for flash messages


# ---------- Storage ----------
def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        return []
    if not isinstance(data, list):
        return []
    return [
        {
            "id": str(item.get("id") or uuid.uuid4().hex),
            "title": str(item["title"]),
            "done": bool(item.get("done", False)),
        }
        for item in data
        if isinstance(item, dict) and item.get("title")
    ]


def save_tasks(tasks):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
    except OSError as error:
        flash(f"Could not save your tasks: {error}", "error")


def current_filter():
    value = request.values.get("filter", "All")
    return value if value in FILTERS else "All"


def back(filter_value):
    return redirect(url_for("index", filter=filter_value))


# ---------- Routes ----------
@app.get("/")
def index():
    tasks = load_tasks()
    selected = current_filter()

    if selected == "Pending":
        visible = [t for t in tasks if not t["done"]]
    elif selected == "Completed":
        visible = [t for t in tasks if t["done"]]
    else:
        visible = tasks

    total = len(tasks)
    completed = sum(1 for t in tasks if t["done"])
    return render_template(
        "index.html",
        tasks=visible,
        filters=FILTERS,
        selected=selected,
        total=total,
        completed=completed,
        pending=total - completed,
        percent=round(completed / total * 100) if total else 0,
    )


@app.post("/add")
def add():
    title = request.form.get("title", "").strip()
    if not title:
        flash("Type a task before adding it.", "error")
    else:
        tasks = load_tasks()
        tasks.append({"id": uuid.uuid4().hex, "title": title[:200], "done": False})
        save_tasks(tasks)
    return back(current_filter())


@app.post("/toggle/<task_id>")
def toggle(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
    save_tasks(tasks)
    return back(current_filter())


@app.post("/delete/<task_id>")
def delete(task_id):
    tasks = [t for t in load_tasks() if t["id"] != task_id]
    save_tasks(tasks)
    return back(current_filter())


@app.post("/clear")
def clear_completed():
    tasks = load_tasks()
    remaining = [t for t in tasks if not t["done"]]
    if len(remaining) == len(tasks):
        flash("There are no completed tasks to clear.", "error")
    else:
        save_tasks(remaining)
    return back(current_filter())


if __name__ == "__main__":
    app.run(debug=True)
