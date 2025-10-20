import os
import json
from flask import Blueprint, render_template, request, redirect, url_for

handy_bp = Blueprint('handy', __name__, template_folder='templates')

DATA_DIR = "data"
COMMANDS_FILE = os.path.join(DATA_DIR, "commands.json")
CATEGORIES_FILE = os.path.join(DATA_DIR, "categories.json")

os.makedirs(DATA_DIR, exist_ok=True)

# --- Utility functions ---
def load_json(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_json(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

commands = load_json(COMMANDS_FILE)
categories = load_json(CATEGORIES_FILE)

# --- Routes ---

@handy_bp.route('/handy', methods=['GET'])
def handy():
    selected_category = request.args.get('category')
    filtered_commands = commands
    if selected_category:
        filtered_commands = [cmd for cmd in commands if cmd['category'] == selected_category]
    return render_template('handy.html', commands=filtered_commands, categories=categories, selected_category=selected_category)

@handy_bp.route('/add_command', methods=['POST'])
def add_command():
    cmd = request.form['command']
    desc = request.form['description']
    category = request.form['category']
    if cmd and desc and category:
        commands.append({'command': cmd, 'description': desc, 'category': category})
        save_json(COMMANDS_FILE, commands)
    return redirect(url_for('handy.handy', category=category))

@handy_bp.route('/delete_command/<int:index>')
def delete_command(index):
    if 0 <= index < len(commands):
        del commands[index]
        save_json(COMMANDS_FILE, commands)
    return redirect(url_for('handy.handy'))

@handy_bp.route('/add_category', methods=['POST'])
def add_category():
    new_category = request.form['new_category'].strip()
    if new_category and new_category not in categories:
        categories.append(new_category)
        save_json(CATEGORIES_FILE, categories)
    return redirect(url_for('handy.handy'))

@handy_bp.route('/delete_category/<category_name>')
def delete_category(category_name):
    if category_name in categories:
        categories.remove(category_name)
        save_json(CATEGORIES_FILE, categories)
        # Also remove commands of that category
        global commands
        commands = [cmd for cmd in commands if cmd['category'] != category_name]
        save_json(COMMANDS_FILE, commands)
    return redirect(url_for('handy.handy'))