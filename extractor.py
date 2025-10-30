# extractor.py
import re
import spacy

nlp = spacy.load("en_core_web_sm")

TECH_KEYWORDS = {
    "react", "angular", "vue",
    "javascript", "typescript", "python", "java",
    "node", "django", "flask", "spring",
    "docker", "kubernetes", "mongodb", "mysql", "postgresql"
}

LOCATION_WORDS = {
    "mumbai", "bangalore", "bengaluru", "delhi", "pune",
    "hyderabad", "chennai", "kolkata"
}

STOPWORDS = {
    "called", "working", "currently", "today", "yesterday", "tomorrow",
    "engineer", "developer", "student", "manager", "friend", "teacher",
    "backend", "frontend", "fullstack", "technology"
}

def clean(s):
    return s.strip().replace(".", "").replace(",", "").title()


# ---------------- PEOPLE ---------------- #
def extract_people(text):
    people = set()
    text_clean = text.replace(".", " ").replace(",", " ")

    # My name is Rohan
    m = re.search(r"(?i)my name is\s+([A-Z][a-z]+)", text_clean)
    if m:
        people.add(clean(m.group(1)))

    # I am Rohan / I'm Rohan
    m = re.search(r"(?i)(?:i am|i'm)\s+([A-Z][a-z]+)", text_clean)
    if m:
        people.add(clean(m.group(1)))

    # I met Ayesha
    m = re.search(r"\bmet\s+([A-Z][a-z]+)\b", text_clean)
    if m:
        people.add(clean(m.group(1)))

    # Rohan works at Infosys
    m = re.search(r"\b([A-Z][a-z]+)\s+works\s+at\b", text_clean)
    if m:
        people.add(clean(m.group(1)))

    # spaCy PERSON detection
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            people.add(clean(ent.text))

    return sorted(p for p in people if p.lower() not in TECH_KEYWORDS and p.lower() not in STOPWORDS)


# ---------------- TOPICS ---------------- #
def extract_topics(text):
    topics = set()
    words = re.findall(r"[A-Za-z]+", text)

    for w in words:
        if w.lower() in TECH_KEYWORDS:
            topics.add(clean(w))

    # Startup ShopEase → topic too
    m = re.search(r"\bstartup (?:called\s+)?([A-Za-z][A-Za-z0-9]+)", text, re.IGNORECASE)
    if m:
        topics.add(clean(m.group(1)))

    return sorted(topics)


# ---------------- PREFERENCES ---------------- #
def extract_preferences(text):
    prefs = []
    m = re.search(r"\bprefer(?:s)?\s+([A-Za-z0-9]+)\s+over\s+([A-Za-z0-9]+)", text, re.IGNORECASE)
    if m:
        prefs.append({
            "category": "language",
            "preference": f"{clean(m.group(1))} over {clean(m.group(2))}"
        })
    return prefs


# ---------------- FACTS (Corrected to avoid mistakes) ---------------- #
def extract_facts(text):
    facts = []
    doc = nlp(text)
    people_list = extract_people(text)

    for ent in doc.ents:
        value = clean(ent.text)

        # Skip if entity is a person or tech/language keyword
        if value in people_list or value.lower() in TECH_KEYWORDS or value.lower() in STOPWORDS:
            continue

        if ent.label_ == "ORG":
            facts.append({"fact": value, "type": "company"})
        elif ent.label_ in ["GPE", "LOC"]:
            facts.append({"fact": value, "type": "location"})

    # Startup ShopEase fallback pattern
    m = re.search(r"\bstartup (?:called\s+)?([A-Za-z][A-Za-z0-9]+)", text, re.IGNORECASE)
    if m:
        startup_name = clean(m.group(1))
        if startup_name not in [f["fact"] for f in facts]:
            facts.append({"fact": startup_name, "type": "company"})

    return facts


# ---------------- MAIN ---------------- #
def extract_entities(text):
    return {
        "people": extract_people(text),
        "topics": extract_topics(text),
        "preferences": extract_preferences(text),
        "facts": extract_facts(text)
    }
