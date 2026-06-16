import re

CATEGORIES = [
    "LANGUAGES",
    "FRONTEND",
    "BACKEND",
    "DATABASES",
    "INFRA / DEVOPS",
    "CS FUNDAMENTALS"
]


def extract_skills(skills_text):

    skills = []

    lines = [
        line.strip()
        for line in skills_text.split("\n")
        if line.strip()
    ]

    for line in lines:

        for category in CATEGORIES:

            if line.startswith(category):

                line = line.replace(
                    category,
                    "",
                    1
                ).strip()

                break

        extracted = re.split(
            r',|·|\|',
            line
        )

        for skill in extracted:

            skill = skill.strip()

            if skill:

                skills.append(skill)

    return sorted(
        list(set(skills))
    )