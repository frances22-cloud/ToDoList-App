from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

todos = []

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/todos")
async def get_todos():
    return todos

@app.post("/api/todos")
async def add_todo(todo: dict):
    todos.append({"id": len(todos) + 1, "text": todo["text"], "done": False})
    return todos[-1]

@app.patch("/api/todos/{todo_id}")
async def toggle_todo(todo_id: int):
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = not t["done"]
            return t

@app.delete("/api/todos/{todo_id}")
async def delete_todo(todo_id: int):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return {"ok": True}