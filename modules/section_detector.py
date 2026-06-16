SECTION_ALIASES = {
    "education": [
        "EDUCATION",
        "ACADEMICS",
        "ACADEMIC BACKGROUND"
    ],

    "experience": [
        "EXPERIENCE",
        "WORK EXPERIENCE",
        "PROFESSIONAL EXPERIENCE",
        "EMPLOYMENT"
    ],

    "skills": [
        "SKILLS",
        "TECHNICAL SKILLS",
        "TECHNICAL EXPERTISE",
        "CORE COMPETENCIES",
        "TECHNOLOGIES",
        "TOOLS"
    ],

    "projects": [
        "PROJECTS",
        "PERSONAL PROJECTS",
        "ACADEMIC PROJECTS"
    ],

    "certifications": [
        "CERTIFICATIONS",
        "CERTIFICATES",
        "LICENSES"
    ],

    "achievements": [
        "ACHIEVEMENTS",
        "COMPETITIONS",
        "COMPETITIONS & ACHIEVEMENTS",
        "AWARDS"
    ],

    "summary": [
        "SUMMARY",
        "PROFILE",
        "OBJECTIVE",
        "ABOUT ME"
    ]
}


def detect_sections(text):

    lines = text.split("\n")

    sections = {
        "education": "",
        "experience": "",
        "skills": "",
        "projects": "",
        "certifications": "",
        "achievements": "",
        "summary": ""
    }

    current_section = None

    for line in lines:

        line = line.strip()

        if not line:
            continue

        found = False

        clean_line = line.upper()

        for section, aliases in SECTION_ALIASES.items():

            if any(
                clean_line == alias.upper()
                or clean_line.startswith(alias.upper())
                for alias in aliases
            ):
                current_section = section
                found = True
                break

        if found:
            continue

        if current_section:
            sections[current_section] += (
                line + "\n"
            )

    return sections