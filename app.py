from flask import Flask, render_template
from handy_app import handy_bp
from tasks_app import tasks_bp
from urls_app import urls_bp
from devtools_app import devtools_bp

app = Flask(__name__)

app.register_blueprint(handy_bp)
app.register_blueprint(tasks_bp)
app.register_blueprint(urls_bp)
app.register_blueprint(devtools_bp)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)

