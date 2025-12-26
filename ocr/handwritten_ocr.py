import easyocr

# Initialize OCR reader once
reader = easyocr.Reader(['en'], gpu=False)


def read_handwritten(image_path, min_confidence=0.4):
    """
    Reads handwritten prescription text using EasyOCR
    and filters low-confidence noise.
    """

    results = reader.readtext(image_path)

    cleaned_lines = []

    for bbox, text, conf in results:
        if conf >= min_confidence:
            cleaned_lines.append(text)

    return "\n".join(cleaned_lines)
