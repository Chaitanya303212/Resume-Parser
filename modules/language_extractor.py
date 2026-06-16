LANGUAGES = {

    "english",
    "hindi",
    "telugu",
    "tamil",
    "malay",
    "mandarin",
    "chinese",
    "french",
    "german",
    "spanish"
}


def extract_languages(text):

    found = []

    lower = text.lower()

    for language in LANGUAGES:

        if language in lower:

            found.append(
                language.title()
            )

    return found