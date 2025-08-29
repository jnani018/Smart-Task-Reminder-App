from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskCreate(BaseModel):
    title: str
    due_at: Optional[datetime] = None

class Task(TaskCreate):
    id: int
    done: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    due_at: Optional[datetime] = None
    done: Optional[bool] = None

class QuickAdd(BaseModel):
    text: str
