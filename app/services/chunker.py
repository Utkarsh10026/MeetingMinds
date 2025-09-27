import spacy
from transformers import AutoTokenizer

nlp = spacy.load("en_core_web_sm")

def chunk_transcript(text, max_tokens=500):
    tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

    doc = nlp(text)
    sentences = [sent.text.strip() for sent in doc.sents]

    chunks = []
    current_chunk = ""

    for sentence in sentences:
        if len(tokenizer.tokenize(current_chunk + sentence)) > max_tokens:
            chunks.append(current_chunk.strip())
            current_chunk = sentence
        else:
            current_chunk += " " + sentence

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks
