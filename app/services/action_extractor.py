import spacy

nlp = spacy.load("en_core_web_sm")
def extract_action_items(text: str) -> list[str]:
    doc = nlp(text)
    actions = []

    for sent in doc.sents:
        s = sent.text.strip()
        lower = s.lower()

        if s.endswith("?"):
            continue  # skip questions

        # Match direct commitments or requests
        if (
            lower.startswith(("i will", "i’ll", "let’s", "please", "can you"))
            or "i will" in lower
            or "i’ll" in lower
            or "we will" in lower
            or "let’s" in lower
            or "please" in lower
            or "can you" in lower
        ):
            actions.append(s)

    return actions
