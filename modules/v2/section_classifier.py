from sentence_transformers import SentenceTransformer
from sentence_transformers import util

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

SECTION_LABELS = {
    "education":
        "education academic qualifications degree university school college",

    "skills":
        "technical skills technologies tech stack programming languages tools competencies",

    "projects":
        "projects personal projects academic projects portfolio work showcase",

    "experience":
        "work experience employment professional experience internships",

    "certifications":
        "certifications certificates licenses credentials",

    "achievements":
        "achievements awards competitions accomplishments",

    "summary":
        "summary profile objective about me professional summary"
}

section_names = list(
    SECTION_LABELS.keys()
)

section_embeddings = model.encode(
    list(SECTION_LABELS.values()),
    convert_to_tensor=True
)


def classify_line(line):

    embedding = model.encode(
        line,
        convert_to_tensor=True
    )

    scores = util.cos_sim(
        embedding,
        section_embeddings
    )[0]

    best_idx = scores.argmax()

    return {
        "section":
        section_names[best_idx],

        "score":
        float(scores[best_idx])
    }