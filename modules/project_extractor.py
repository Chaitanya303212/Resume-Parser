def extract_projects(project_text):

    projects = []

    lines = [
        line.strip()
        for line in project_text.split("\n")
        if line.strip()
    ]

    current_project = None

    for line in lines:

        # Ignore bullet points as project titles
        if "•" in line and not line.startswith("•"):

            parts = line.split("•", 1)

            project_name = parts[0].strip()

            project_desc = (
                parts[1].strip()
                if len(parts) > 1
                else ""
            )

            if current_project:
                projects.append(current_project)

            current_project = {
                "name": project_name,
                "description": project_desc,
                "details": ""
            }

        else:

            if current_project:
                current_project["details"] += (
                    line + " "
                )

    if current_project:
        projects.append(current_project)

    return projects