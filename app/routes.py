from flask import Blueprint, render_template, request, redirect, url_for, flash
from .extensions import db
from .models import Task

main = Blueprint("main", __name__)

@main.get("/")
def index():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template("index.html", tasks=tasks)

@main.post("/tasks")
def create_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    if not title or len(title) > 120:
        flash("Enter a valid task title (1-120 characters).")
        return redirect(url_for("main.index"))

    task = Task(title=title, description=description)

    try:
        db.session.add(task)
        db.session.commit()
        flash("Task created successfully!")
    except Exception:
        db.session.rollback()
        flash("Unable to create task.")

    return redirect(url_for("main.index"))

@main.post("/tasks/<int:task_id>/toggle")
def toggle_task(task_id):
    task = db.session.get(Task, task_id)

    if task is None:
        return {"error": "Task not found"}, 404

    task.completed = not task.completed
    db.session.commit()

    return redirect(url_for("main.index"))

@main.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
    task = db.session.get(Task, task_id)

    if task is None:
        return {"error": "Task not found"}, 404

    db.session.delete(task)
    db.session.commit()

    flash("Task deleted successfully!")
    return redirect(url_for("main.index"))
