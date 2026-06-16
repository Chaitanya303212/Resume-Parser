import re


MONTHS = (
    "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"
)

DATE_PATTERN = re.compile(
    r"(19|20)\d{2}.*?(Present|(19|20)\d{2})",
    re.IGNORECASE
)


def parse_header(line):

    line = " ".join(line.split())

    # DATE + COMPANY
    m = re.match(
        r"^(.+?(?:Present|\d{4}))\s+([A-Z][A-Za-z0-9,&()./\- ]+)$",
        line
    )

    if m:

        duration = m.group(1).strip()
        company = m.group(2).strip()

        return company, duration

    # COMPANY + DATE
    m = re.match(
        r"^([A-Z][A-Za-z0-9,&()./\- ]+)\s+(.+?(?:Present|\d{4}))$",
        line
    )

    if m:

        company = m.group(1).strip()
        duration = m.group(2).strip()

        return company, duration

    return "", line

def extract_experience(experience_text):

    if not experience_text.strip():
        return []

    lines = [
        line.strip()
        for line in experience_text.split("\n")
        if line.strip()
    ]

    blocks = []
    current_block = []

    for line in lines:

        if DATE_PATTERN.search(line):

            if current_block:
                blocks.append(current_block)

            current_block = [line]

        else:
            current_block.append(line)

    if current_block:
        blocks.append(current_block)

    experiences = []

    for block in blocks:

        if len(block) < 2:
            continue

        header = block[0]

        # Skip summary headers
        if (
            len(header.split()) <= 4
            and "Present" in header
        ):
            continue

        company, duration = parse_header(
            header
        )

        title = ""

        for line in block[1:4]:

            if (
                len(line) < 80
                and not line.startswith("(")
                and "Responsibilities" not in line
                and "Leadership" not in line
            ):
                title = line
                break

        description_lines = []

        title_found = False

        for line in block[1:]:

            if (
                not title_found
                and line == title
            ):
                title_found = True
                continue

            if title_found:
                description_lines.append(line)

        description = " ".join(
            description_lines
        )

        experiences.append(
            {
                "company": company,
                "title": title,
                "duration": duration,
                "description": description
            }
        )

    return experiences