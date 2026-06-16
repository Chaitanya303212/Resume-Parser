from modules.resume_parser import parse_resume
import json

result = parse_resume(
    "resumes/Chaitanya_Resume-2.pdf"
)

print(
    json.dumps(
        result,
        indent=4
    )
)