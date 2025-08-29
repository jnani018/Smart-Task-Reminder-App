# Smart Task Reminder App

A simple full-stack task reminder app.

## Features
- Add, edit, delete tasks
- Set due dates and mark done
- Basic AI quick-add stub (parse text like "pay rent tomorrow")
- Daily summary endpoint

## Tech Stack
- **Backend:** FastAPI
- **Frontend:** React (Vite scaffold)
- **Database:** In-memory store (extendable to Postgres/Redis)
- **CI:** GitHub Actions workflow

## Run API
```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
```
Visit: http://127.0.0.1:8000/docs

## Run Web
```bash
cd web
npm install
npm run dev
```
