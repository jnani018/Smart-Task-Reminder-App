from fastapi import APIRouter
from datetime import datetime
from api.core.store import STORE

router = APIRouter()

@router.get("/daily")
def daily_summary():
    today = datetime.utcnow().date()
    today_tasks = [t.title for t in STORE.tasks.values() if t.due_at and t.due_at.date() == today]
    if not today_tasks:
        return {"summary": "No tasks due today."}
    return {"summary": "Today's tasks: " + "; ".join(today_tasks)}
