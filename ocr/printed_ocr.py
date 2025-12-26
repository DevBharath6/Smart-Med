import easyocr
import re

# Initialize OCR reader once
reader = easyocr.Reader(['en'], gpu=False)

# Common noise words found on medicine images
NOISE_WORDS = [
    "www", "http", "alamy", "image", "stock", "photo", "id"
]

def read_printed(image_path, min_confidence=0.4):
    """
    Reads printed medicine text using EasyOCR,
    filters noise and low-confidence text.
    """

    results = reader.readtext(image_path)

    cleaned_tokens = []

    for bbox, text, conf in results:
        if conf < min_confidence:
            continue

        token = text.lower()

        # Remove noise words
        if any(noise in token for noise in NOISE_WORDS):
            continue

        # Normalize dosage spacing (500 mg -> 500mg)
        token = re.sub(r"(\d+)\s+(mg|ml)", r"\1\2", token)

        # Remove unwanted symbols
        token = re.sub(r"[^a-zA-Z0-9\s\-]", "", token)

        cleaned_tokens.append(token)

    return " ".join(cleaned_tokens)
