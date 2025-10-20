import os
import json
from flask import Blueprint, render_template, request, redirect, url_for

urls_bp = Blueprint('urls', __name__, template_folder='templates')

DATA_DIR = "data"
URLS_FILE = os.path.join(DATA_DIR, "urls.json")

os.makedirs(DATA_DIR, exist_ok=True)

# --- Utility functions ---
def load_urls():
    if os.path.exists(URLS_FILE):
        with open(URLS_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_urls(urls):
    with open(URLS_FILE, "w") as f:
        json.dump(urls, f, indent=4)

urls = load_urls()

# --- Routes ---
@urls_bp.route('/urls')
def urls_page():
    return render_template('urls.html', urls=urls)

@urls_bp.route('/add_url', methods=['POST'])
def add_url():
    url = request.form.get('url').strip()
    description = request.form.get('description').strip()
    if url and description:
        urls.append({'url': url, 'description': description})
        save_urls(urls)
    return redirect(url_for('urls.urls_page'))

@urls_bp.route('/delete_url/<int:index>')
def delete_url(index):
    if 0 <= index < len(urls):
        del urls[index]
        save_urls(urls)
    return redirect(url_for('urls.urls_page'))
