import spacy

nlp = spacy.load("en_core_web_sm")

def extract_deadlines(text: str) -> list[str]:
    doc = nlp(text)
    deadlines = []

    for ent in doc.ents:
        if ent.label_ in ["DATE", "TIME"]:
            deadlines.append(ent.text)

    return list(set(deadlines))  # deduplicate
