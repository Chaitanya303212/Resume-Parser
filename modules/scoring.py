 
import re


SECTION_WORDS = {

    "EDUCATION",
    "EXPERIENCE",
    "PROJECTS",
    "SKILLS",
    "SUMMARY",
    "PROFILE",
    "PARTICULARS",
    "CERTIFICATIONS",
    "ACHIEVEMENTS",
    "EMPLOYMENT",
    "PROFESSIONAL",
    "TECHNICAL"

}


def score_name(text):

    score = 0

    text = text.strip()

    if not text:
        return -999

    # Only letters, spaces, dots

    if re.fullmatch(
        r"[A-Za-z\s\.]+",
        text
    ):
        score += 5

    words = text.split()

    # Most names are 2-4 words

    if 2 <= len(words) <= 4:
        score += 4

    # Proper title case

    if all(
        word[:1].isupper()
        for word in words
    ):
        score += 4

    # Penalize section headings

    for word in words:

        if word.upper() in SECTION_WORDS:
            score -= 10

    # Penalize email

    if "@" in text:
        score -= 20

    # Penalize numbers

    if re.search(r"\d", text):
        score -= 10

    # Penalize URLs

    if ".com" in text.lower():
        score -= 20

    if "http" in text.lower():
        score -= 20

    # Penalize ALL CAPS

    if text.isupper():
        score -= 5

    # Penalize very long lines

    if len(text) > 40:
        score -= 5

    return score
 
