from fastapi import APIRouter, UploadFile, File
from app.services.chunker import chunk_transcript
from app.services.summarizer import summarize_text
from app.services.sentiment import analyze_sentiment
from app.services.action_extractor import extract_action_items
from app.services.decision_extractor import extract_decisions
from app.services.deadline_extractor import extract_deadlines

router = APIRouter()  # ❌ no prefix here

@router.post("/analyze/")
async def analyze_meeting(file: UploadFile = File(...)):
    content = await file.read()

    if file.filename.endswith(".txt"):
        text = content.decode("utf-8")

    else:
        return {"error": "Unsupported file format. Please upload .txt, .mp3, or .wav"}

    # Summarize full transcript
    summary = summarize_text(text)

    # Sentiment (cap to 512 tokens)
    sentiment = analyze_sentiment(text[:1000])

    # Action Items
    action_items = extract_action_items(text)

    # Decisions
    decisions = extract_decisions(text)

    # Deadlines
    deadlines = extract_deadlines(text)

    return {
        "summary": summary,
        "sentiment": sentiment,
        "action_items": action_items,
        "decisions": decisions,
        "deadlines": deadlines
    }
