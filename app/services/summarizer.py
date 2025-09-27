# app/services/summarizer.py
from transformers import pipeline

summarizer = pipeline(
    "summarization",
    model="philschmid/bart-large-cnn-samsum",
    tokenizer="philschmid/bart-large-cnn-samsum"
)

def summarize_text(text: str, max_chunk_tokens: int = 800) -> str:
    # Basic chunking strategy
    chunks = []
    current_chunk = []

    for sentence in text.split("."):
        if sum(len(s.split()) for s in current_chunk) + len(sentence.split()) < max_chunk_tokens:
            current_chunk.append(sentence)
        else:
            chunks.append(". ".join(current_chunk) + ".")
            current_chunk = [sentence]

    if current_chunk:
        chunks.append(". ".join(current_chunk) + ".")

    # Summarize each chunk
    summaries = []
    for chunk in chunks:
        result = summarizer(chunk.strip(), max_length=256, min_length=50, do_sample=False)
        summaries.append(result[0]['summary_text'])

    # Join summaries
    return "\n".join(summaries)
