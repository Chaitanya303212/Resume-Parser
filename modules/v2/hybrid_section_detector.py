from modules.section_detector import SECTION_ALIASES
from modules.v2.section_classifier import classify_line


MIN_SCORE = 0.50


def detect_section_header(line):

    clean_line = line.strip().upper()

    # V1 Alias Match
    for section, aliases in SECTION_ALIASES.items():

        if any(
            clean_line == alias.upper()
            or clean_line.startswith(alias.upper())
            for alias in aliases
        ):
            return section

    # V2 Semantic Match
    result = classify_line(line)

    if result["score"] >= MIN_SCORE:

        return result["section"]

    return None