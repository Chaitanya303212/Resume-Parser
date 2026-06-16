 
import re


def extract_basic_info(text):

    # -------------------------
    # Email
    # -------------------------

    email_match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    email = (
        email_match.group()
        if email_match
        else ""
    )

    # -------------------------
    # Phone
    # -------------------------

    phone_match = re.search(
        r'(\+\d{1,3}[\s-]?\d{5}[\s-]?\d{5}|\d{10})',
        text
    )

    phone = (
        phone_match.group()
        if phone_match
        else ""
    )

    # -------------------------
    # Name
    # -------------------------

    name = ""

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    # Look for "Name : John Doe"

    for line in lines[:20]:

        if "name" in line.lower():

            parts = line.split(":")

            if len(parts) > 1:

                candidate = parts[-1].strip()

                if len(candidate.split()) >= 2:

                    name = candidate
                    break

    # Fallback

    if not name and lines:

        name = lines[0]

    return {
        "name": name,
        "email": email,
        "phone": phone
    }
 
