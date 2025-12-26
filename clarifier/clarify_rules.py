import re

# Medical abbreviation expansion rules
RULES = {
    # Frequency
    r"\bOD\b": "once daily",
    r"\bBD\b": "twice daily",
    r"\bTDS\b": "three times daily",
    r"\bQID\b": "four times daily",
    r"\bSOS\b": "when required",
    r"\bHS\b": "at bedtime",
    r"\bPRN\b": "as needed",

    # Medicine form
    r"\bTAB\b": "tablet",
    r"\bCAP\b": "capsule",
    r"\bINJ\b": "injection",
    r"\bSYP\b": "syrup",

    # Food instructions
    r"\bAF\b": "after food",
    r"\bBF\b": "before food",
    r"\bPC\b": "after food",
    r"\bAC\b": "before food",
}

# Noise words commonly produced by OCR
NOISE_WORDS = [
    "www", "http", "alamy", "image", "stock", "photo", "id"
]


def clarify_text(text: str) -> str:
    if not text or not text.strip():
        return ""

    t = text.lower()

    # Remove noise words
    for noise in NOISE_WORDS:
        t = re.sub(rf"\b{noise}\b", " ", t)

    # Apply abbreviation expansion
    for rule, repl in RULES.items():
        t = re.sub(rule, repl, t, flags=re.IGNORECASE)

    # Normalize dosage spacing (500 mg → 500mg)
    t = re.sub(r"(\d+)\s+(mg|ml)", r"\1\2", t)

    # Remove extra symbols
    t = re.sub(r"[^a-zA-Z0-9\s\-]", " ", t)

    # Normalize spaces
    t = re.sub(r"\s+", " ", t).strip()

    return t
