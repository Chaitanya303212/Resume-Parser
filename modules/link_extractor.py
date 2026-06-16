import re


def extract_links(text):

    result = {
        "linkedin": "",
        "github": "",
        "portfolio": ""
    }

    # LinkedIn

    linkedin_match = re.search(
        r"linkedin\.com/in/[^\s]+",
        text,
        re.IGNORECASE
    )

    if linkedin_match:

        result["linkedin"] = (
            linkedin_match.group()
        )

    # GitHub

    github_match = re.search(
        r"github\.com/[^\s]+",
        text,
        re.IGNORECASE
    )

    if github_match:

        result["github"] = (
            github_match.group()
        )

    # Portfolio

    urls = re.findall(
        r"(?:https?:\/\/)?(?:www\.)?[a-zA-Z0-9\-]+\.(?:com|dev|io|app|site|xyz|vercel\.app)[^\s]*",
        text
    )

    for url in urls:

        lower = url.lower()

        if (
    "linkedin" not in lower
    and "github" not in lower
    and "gmail" not in lower
    and "yahoo" not in lower
    and "outlook" not in lower
    and "hotmail" not in lower
):

            result["portfolio"] = url

            break

    return result