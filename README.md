# 📝 TodoList App

A simple todo list web app built with **FastAPI** and **Python**, containerised with **Docker**.

---

## Features

- Add todos
- Mark todos as complete
- Delete todos
- Data resets on container restart (in-memory storage)

---

## Project Structure

```
ToDoList-App/
├── main.py              # FastAPI backend (API routes)
├── requirements.txt     # Python dependencies
├── Dockerfile           # Instructions to build the Docker image
├── .dockerignore        # Files to exclude from the Docker build
└── templates/
    └── index.html       # Frontend (HTML + CSS + JavaScript)
```

---

## Requirements

- [Docker](https://www.docker.com/) installed on your machine
- That's it — no Python or pip needed locally to run via Docker

---

## Running with Docker

### 1. Build the image

```bash
docker build -t todolist-app .
```

### 2. Run the container

```bash
docker run -p 8000:8000 todolist-app
```

### 3. Open the app

Visit **http://localhost:8000** in your browser.

---

## Running Locally (without Docker)

If you want to run the app directly on your machine:

```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn main:app --reload --port 8000
```

Visit **http://localhost:8000** in your browser.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Serves the frontend UI |
| GET | `/api/todos` | Get all todos |
| POST | `/api/todos` | Create a new todo |
| PATCH | `/api/todos/{id}` | Toggle a todo complete/incomplete |
| DELETE | `/api/todos/{id}` | Delete a todo |

You can also explore the API interactively at **http://localhost:8000/docs**
---

## Useful Docker Commands

```bash
# Run in background (detached mode)
docker run -d -p 8000:8000 --name mytodo todolist-app

# View running containers
docker ps

# View container logs
docker logs mytodo

# Stop the container
docker stop mytodo

# Remove the container
docker rm mytodo

# Remove the image
docker rmi todolist-app
```

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Server | Uvicorn |
| Container | Docker |

---

