import os
import json
from flask import Blueprint, render_template, request, redirect, url_for

tasks_bp = Blueprint('tasks', __name__, template_folder='templates')

DATA_DIR = "data"
TASKS_FILE = os.path.join(DATA_DIR, "tasks.json")

os.makedirs(DATA_DIR, exist_ok=True)

# --- Utility functions ---
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

tasks = load_tasks()

# --- Routes ---
@tasks_bp.route('/tasks')
def tasks_page():
    return render_template('tasks.html', tasks=tasks)

@tasks_bp.route('/add_task', methods=['POST'])
def add_task():
    name = request.form.get('name').strip()
    description = request.form.get('description').strip()
    date_done = request.form.get('date_done').strip()
    jira_ticket = request.form.get('jira_ticket').strip()
    if name and description and date_done:
        tasks.append({
            'name': name,
            'description': description,
            'date_done': date_done,
            'jira_ticket': jira_ticket
        })
        save_tasks(tasks)
    return redirect(url_for('tasks.tasks_page'))

@tasks_bp.route('/delete_task/<int:index>')
def delete_task(index):
    if 0 <= index < len(tasks):
        del tasks[index]
        save_tasks(tasks)
    return redirect(url_for('tasks.tasks_page'))
