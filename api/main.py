from fastapi import FastAPI
from api.routers import tasks, summary

app = FastAPI(title="Smart Task Reminder")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(tasks.router, prefix="/task", tags=["task"])
app.include_router(summary.router, prefix="/summary", tags=["summary"])
