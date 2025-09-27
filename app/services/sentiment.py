from transformers import pipeline

# Load sentiment pipeline
sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def analyze_sentiment(text: str) -> str:
    result = sentiment_analyzer(text[:512])[0]  # Limit to 512 tokens
    label = result['label']
    return "Positive" if label == "POSITIVE" else "Negative"
