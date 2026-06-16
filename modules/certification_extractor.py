import re


CERT_KEYWORDS = {

    "acca",
    "fcca",
    "cpa",

    "aws",
    "oracle",
    "google",
    "microsoft",
    "cisco",

    "nptel",
    "coursera",
    "udemy",

    "certified",
    "certification",
    "certificate"
}


SKILL_WORDS = {

    "excel",
    "word",
    "powerpoint",
    "office suite",
    "microsoft office"
}


def extract_certifications(text):

    certifications = []

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        lower = line.lower()

        # Ignore long paragraphs

        if len(line.split()) > 12:
            continue

        # Ignore software skills

        if any(
            skill in lower
            for skill in SKILL_WORDS
        ):
            continue

        # Match certification keywords

        if any(
            keyword in lower
            for keyword in CERT_KEYWORDS
        ):

            certifications.append(line)

    return list(
        dict.fromkeys(certifications)
    )