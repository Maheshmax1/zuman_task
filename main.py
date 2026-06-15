from fastapi import FastAPI, HTTPException
from models import Task, TaskCreate, StatusUpdate, TaskStatus

app = FastAPI(
    title="AI Agent Task Manager",
    description="Simple REST API for managing AI agent tasks",
    version="1.0.0"
)

tasks = {}
task_counter = 1


@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    global task_counter

    new_task = Task(
        id=task_counter,
        agent_id=task.agent_id,
        description=task.description,
        status=TaskStatus.PENDING
    )

    tasks[task_counter] = new_task
    task_counter += 1

    return new_task


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]


@app.patch("/tasks/{task_id}/status", response_model=Task)
def update_task_status(task_id: int, update: StatusUpdate):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task = tasks[task_id]
    task.status = update.status

    return task


@app.get("/agents/{agent_id}/tasks")
def get_agent_tasks(agent_id: str):
    agent_tasks = [
        task for task in tasks.values()
        if task.agent_id == agent_id
    ]

    return {
        "agent_id": agent_id,
        "tasks": agent_tasks
    }