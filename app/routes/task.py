from fastapi import APIRouter, HTTPException
from app.schemas import TaskCreate, TaskResponse

router = APIRouter()

fake_tasks = {}
task_id_counter = 1

@router.post("/", response_model=TaskResponse)
def create_task(task: TaskCreate):
    global task_id_counter
    new_task = task.dict()
    new_task["id"] = task_id_counter
    fake_tasks[task_id_counter] = new_task
    task_id_counter += 1
    return new_task

@router.get("/", response_model=list[TaskResponse])
def get_tasks():
    return list(fake_tasks.values())

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    if task_id not in fake_tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return fake_tasks[task_id]
