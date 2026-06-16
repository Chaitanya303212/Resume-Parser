from modules.resume_parser import parse_resume
import os
import json

files = [
    os.path.join("resumes", file)
    for file in os.listdir("resumes")
    if file.lower().endswith(
        (".pdf", ".docx", ".png", ".jpg", ".jpeg")
    )
]

for file in files:

    print("\n" + "=" * 80)
    print("FILE:", file)
    print("=" * 80)

    try:

        result = parse_resume(file)

        print(
            json.dumps(
                result,
                indent=4
            )
        )

    except Exception as e:

        print(
            f"ERROR: {e}"
        )