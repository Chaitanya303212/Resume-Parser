import re


def extract_achievements(text):

    achievements = []

    lines = text.split("\n")

    keywords = [

        "top",
        "rank",
        "winner",
        "finalist",
        "hackathon",
        "award",
        "leetcode",
        "codeforces",
        "hackerrank"

    ]

    for line in lines:

        line = line.strip()

        if not line:
            continue

        lower = line.lower()

        # Skip section headers

        if "achievement" in lower:
            continue

        if "competition" in lower:
            continue

        # Skip fully uppercase headings

        if line.isupper():
            continue

        if any(
            keyword in lower
            for keyword in keywords
        ):

            achievements.append(line)

    return list(
        dict.fromkeys(
            achievements
        )
    )