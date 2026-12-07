
import re
import json


def extract_email(text):
    match = re.search(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        text
    )
    return match.group(0) if match else None


def extract_phone(text):
    match = re.search(
        r'(?<!\d)(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)',
        text
    )
    return re.sub(r'\D', '', match.group(0)) if match else None


def extract_name(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    # Assumption: candidate name is usually near the top
    for line in lines[:5]:
        if (
            not re.search(r'@|www\.|https?://|\d{5,}', line, re.I)
            and len(line.split()) <= 5
            and re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", line)
        ):
            return line

    return "Not found"


def extract_section(text, section_names):
    lines = text.splitlines()
    captured = []
    inside_section = False

    headings = [
        "education", "academic qualifications",
        "experience", "work experience",
        "projects", "personal projects",
        "certifications", "certificates",
        "skills", "technical skills"
    ]

    for line in lines:
        cleaned = line.strip().lower().rstrip(" :")

        if cleaned in section_names:
            inside_section = True
            continue

        if inside_section and cleaned in headings:
            break

        if inside_section and line.strip():
            captured.append(line.strip())

    return captured


def extract_skills(text):
    known_skills = [
        "Python", "Java", "C++", "SQL", "PostgreSQL",
        "MySQL", "Machine Learning", "Deep Learning",
        "NLP", "Generative AI", "FastAPI", "Flask",
        "Django", "TensorFlow", "PyTorch", "Scikit-learn",
        "Pandas", "NumPy", "Matplotlib", "HTML", "CSS",
        "JavaScript", "React", "MongoDB", "Power BI",
        "Excel", "Git", "Docker", "LangChain"
    ]

    found = []

    for skill in known_skills:
        pattern = r'(?<!\w)' + re.escape(skill) + r'(?!\w)'

        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    return found


def calculate_quality_score(text, resume):
    score = 0

    # Contact information
    if resume["candidate_name"] != "Not found":
        score += 10
    if resume["email"]:
        score += 10
    if resume["phone"]:
        score += 10

    # Resume sections
    if resume["skills"]:
        score += 15
    if resume["education"]:
        score += 15
    if resume["experience"]:
        score += 15
    if resume["projects"]:
        score += 15
    if resume["certifications"]:
        score += 5

    # Measurable achievements
    if re.search(r'\b\d+(\.\d+)?\s*%|\b\d+\s*(users|records|projects|clients)\b',
                 text, re.IGNORECASE):
        score += 5

    return min(score, 100)


def generate_suggestions(resume, text):
    suggestions = []

    if not resume["projects"]:
        suggestions.append("Add project descriptions with technologies used")

    if not resume["experience"]:
        suggestions.append("Include internship or relevant work experience")

    if not re.search(r'\b\d+(\.\d+)?\s*%', text):
        suggestions.append("Add measurable project achievements")

    if len(resume["skills"]) < 5:
        suggestions.append("Include more relevant technical skills")

    if len(text.split()) < 150:
        suggestions.append("Improve the resume content with relevant details")

    if not resume["certifications"]:
        suggestions.append("Add relevant certifications if available")

    return suggestions


def parse_resume(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    resume = {
        "candidate_name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_section(
            text, ["education", "academic qualifications"]
        ),
        "experience": extract_section(
            text, ["experience", "work experience"]
        ),
        "projects": extract_section(
            text, ["projects", "personal projects"]
        ),
        "certifications": extract_section(
            text, ["certifications", "certificates"]
        )
    }

    resume["quality_score"] = calculate_quality_score(text, resume)
    resume["suggestions"] = generate_suggestions(resume, text)

    return resume


if __name__ == "__main__":
    result = parse_resume("resume_text.txt")

    print(json.dumps(result, indent=4))
