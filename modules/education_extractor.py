import re


def extract_education(education_text):

    education_list = []

    lines = [
        line.strip()
        for line in education_text.split("\n")
        if line.strip()
    ]

    i = 0

    while i < len(lines):

        institution = lines[i]

        degree = ""
        year = ""
        score = ""

        if i + 1 < len(lines):

            next_line = lines[i + 1]

            year_match = re.search(
                r'(20\d{2}\s*[–-]\s*20\d{2}|20\d{2})',
                institution + " " + next_line
            )

            if year_match:
                year = year_match.group()

            score_match = re.search(
                r'(\d+\.\d+|\d+\%)',
                institution + " " + next_line
            )

            if score_match:
                score = score_match.group()

            degree = next_line

        education_list.append(
            {
                "institution": institution,
                "degree": degree,
                "year": year,
                "score": score
            }
        )

        i += 2

    return education_list