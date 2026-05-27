# Smart B-roll Placement Detector

A small full-stack tool that analyzes a video transcript and suggests where B-roll cutaway footage should be placed.

## Tech Stack

- Backend: FastAPI + Python
- Frontend: React + Vite
- Detection: Rule-based keyword and scoring logic

## How to Run

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn python-multipart
python -m uvicorn main:app --reload