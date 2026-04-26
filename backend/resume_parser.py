from PyPDF2 import PdfReader
import re

KNOWN_SKILLS = [
    "Python", "Java", "SQL", "Machine Learning",
    "AWS", "Django", "Flask", "React"
]

# -------------------------
# Extract raw text
# -------------------------
def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# -------------------------
# Extract name safely
# -------------------------
def extract_name(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    for line in lines[:15]:

        if "%" in line or "@" in line:
            continue

        if re.search(r"\d", line):
            continue

        words = line.split()

        if 2 <= len(words) <= 4 and all(w.isalpha() for w in words):
            return line.title()

    return "Unknown Candidate"


# -------------------------
# Extract skills + name
# -------------------------
def extract_skills_from_resume(file):
    text = PdfReader(file).pages[0].extract_text()

    name = "Unknown Candidate"

    found_skills = []
    for skill in KNOWN_SKILLS:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return name, found_skills