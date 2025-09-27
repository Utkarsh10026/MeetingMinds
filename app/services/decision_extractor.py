import spacy

nlp = spacy.load("en_core_web_sm")

def extract_decisions(text: str) -> list[str]:
    doc = nlp(text)
    decisions = []

    for sent in doc.sents:
        s = sent.text.strip()
        lower = s.lower()

        if "we decided" in lower or "we’ve decided" in lower or "let’s" in lower or "we will" in lower:
            decisions.append(s)

    return decisions
