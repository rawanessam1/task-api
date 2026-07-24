from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

"""
@app.get("/")
def home():
    return {"message": "Hello World"}
"""

tasks = [
    {
        "id":1,
        "title":"Study",
        "done":False
    },
    {
        "id":2,
        "title":"Shopping",
        "done":True
    },
    {
        "id":3,
        "title":"Exercise",
        "done":False
    }
]

@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }

@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
# stage 3
class TaskCreate(BaseModel):
    title: Optional[str] = None

@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    if task.title is None or task.title.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False
    }
    tasks.append(new_task)
    return new_task
