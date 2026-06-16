from modules.text_extractor import extract_text
from modules.basic_info_extractor import extract_basic_info
from modules.section_detector import detect_sections
from modules.education_extractor import extract_education
from modules.project_extractor import extract_projects
from modules.skill_extractor import extract_skills
from modules.experience_extractor import extract_experience
from modules.certification_extractor import extract_certifications
from modules.achievement_extractor import extract_achievements
from modules.language_extractor import extract_languages
from modules.location_extractor import extract_location
 


def parse_resume(file_path):

    text = extract_text(file_path)

    contact = extract_basic_info(text)
    print("CONTACT DEBUG:", contact)

    sections = detect_sections(text)

    education = extract_education(
        sections.get("education", "")
    )

    projects = extract_projects(
        sections.get("projects", "")
    )

    skills = extract_skills(
        sections.get("skills", "")
    )

    experience = extract_experience(
        sections.get("experience", "")
    )

    certifications = extract_certifications(
        text
    )

    achievements = extract_achievements(
        text
    )

    languages = extract_languages(
        text
    )

    location = extract_location(
        text
    )

    result = {

        "name": contact.get(
            "name", ""
        ),

        "email": contact.get(
            "email", ""
        ),

        "phone": contact.get(
            "phone", ""
        ),

        "education": education,

        "projects": projects,

        "skills": skills,

        "experience": experience,

        "certifications": certifications,

        "achievements": achievements,

        "languages": languages,

        "location": location

    }

    return result