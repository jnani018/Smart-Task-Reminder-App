from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime, timedelta
from api.schemas import Task, TaskCreate, TaskUpdate, QuickAdd
from api.core.store import STORE

router = APIRouter()

@router.get("", response_model=List[Task])
def list_tasks():
    return list(STORE.tasks.values())

@router.post("", response_model=Task, status_code=201)
def create_task(body: TaskCreate):
    tid = STORE.next_id()
    task = Task(id=tid, **body.dict())
    STORE.tasks[tid] = task
    return task

@router.patch("/{tid}", response_model=Task)
def update_task(tid: int, body: TaskUpdate):
    if tid not in STORE.tasks:
        raise HTTPException(404, "Task not found")
    data = STORE.tasks[tid].dict()
    for k, v in body.dict(exclude_unset=True).items():
        data[k] = v
    STORE.tasks[tid] = Task(**data)
    return STORE.tasks[tid]

@router.delete("/{tid}", status_code=204)
def delete_task(tid: int):
    if tid in STORE.tasks:
        del STORE.tasks[tid]
    return

@router.post("/quick-add", response_model=Task, status_code=201)
def quick_add(body: QuickAdd):
    tid = STORE.next_id()
    due = datetime.utcnow() + timedelta(days=1)
    task = Task(id=tid, title=body.text, due_at=due)
    STORE.tasks[tid] = task
    return task
