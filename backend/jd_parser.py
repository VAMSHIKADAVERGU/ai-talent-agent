import re

KNOWN_SKILLS = [
    "Python", "Django", "Flask", "AWS", "REST",
    "Java", "Spring", "Microservices", "GraphQL"
]

def extract_skills(jd_text):
    skills_found = []
    jd_lower = jd_text.lower()

    for skill in KNOWN_SKILLS:
        if skill.lower() in jd_lower:
            skills_found.append(skill)

    return skills_found


def extract_experience(jd_text):
    match = re.search(r'(\d+)\+?\s*years', jd_text.lower())
    if match:
        return int(match.group(1))
    return 0


# 🔴 THIS MUST EXIST EXACTLY LIKE THIS
def parse_jd(jd_text):
    skills = extract_skills(jd_text)
    experience = extract_experience(jd_text)

    return {
        "skills": skills,
        "experience": experience

    }