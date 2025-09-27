from fastapi import FastAPI
from app.routers import meeting

app = FastAPI(
    title="MeetingMind – GenAI Meeting Analyzer"
)

app.include_router(meeting.router, prefix="/meeting")
