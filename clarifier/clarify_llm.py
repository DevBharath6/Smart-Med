import os
from groq import Groq

API_KEY = os.getenv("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")

client = Groq(api_key=API_KEY) if API_KEY else None


def clarify_with_llm(text):
    if not text or not text.strip():
        return "No medicine text available."

    # Fallback if Groq not available
    if client is None:
        return text  # return raw OCR text safely

    prompt = f"""
You are a medical prescription expert.

Clean the OCR text and extract medicines.

FORMAT:
Medicine - Dosage - Instructions

Input:
{text}

Output:
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
            max_tokens=300
        )

        cleaned = response.choices[0].message.content.strip()

        final_lines = []
        for line in cleaned.split("\n"):
            line = line.strip()
            if "-" in line and len(line.split()) >= 3:
                final_lines.append(line)

        return "\n".join(final_lines) if final_lines else text

    except Exception as e:
        # Absolute safety fallback
        return text
