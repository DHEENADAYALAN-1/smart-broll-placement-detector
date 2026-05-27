import json
from typing import Optional
from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from detector import detect_broll

app = FastAPI(title="Smart B-roll Placement Detector")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Smart B-roll Placement Detector API is running"}


@app.post("/detect")
def detect(transcript: Optional[dict] = Body(default=None)):
    if transcript is None or "segments" not in transcript:
        with open("transcript.json", "r", encoding="utf-8") as file:
            transcript = json.load(file)

    placements = detect_broll(transcript)

    return {
        "video_id": transcript["video_id"],
        "title": transcript["title"],
        "duration_seconds": transcript["duration_seconds"],
        "segments": transcript["segments"],
        "placements": placements
    }