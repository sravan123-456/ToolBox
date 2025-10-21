# 🧰 ToolBox

**DevHub** is a lightweight Flask-based dashboard to organize and manage all your **developer tools, utilities, and service URLs** in one place.  
It provides a clean UI where you can **add, remove, and manage sub-URLs** for your internal tools or applications.  

---

## 🚀 Features

- 🧩 Add and remove sub-URLs dynamically  
- 🖼️ Add logos for each application  
- 📂 Data persistence using `data/devtools.json`  
- 💾 JSON auto-creation on first run (no manual setup required)  
- ⚡ Simple Flask backend with Jinja2 templates  
- 🐳 Dockerized for easy deployment

🐳 **Docker Deployment**

Build the image:
docker build -t toolbox:latest .
Run the container with volume for persistence:
docker run -d -p 3000:3000 \
  -v $(pwd)/data:/app/data \
  --name toolbox \
  toolbox:latest

Open your browser:
http://localhost:3000

🧩 **Data Persistence**

All URLs and app info are stored in:

data/devtools.json
data/categories.json
data/commands.json
data/tasks.json
data/urls.json

When you add or remove sub-URLs in the UI, the changes are automatically written to this file.
If you’re running in Docker, ensure the folder is mounted as a volume to persist data between container restarts.

🧠 **Example Use Cases**

Keep track of all your internal tools (Grafana, Kibana, Jenkins, GitLab, etc.)
Create grouped links for different projects or teams
Use it as your personal DevOps or Developer portal
Quickly launch dev utilities from one dashboard

🧑‍💻 **Author**

Sravan Reddy
Site Reliability Engineer / DevOps Engineer
