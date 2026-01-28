import os
import re
from typing import Dict, List, Set

import pdfplumber
from docx import Document


# MVP skills list (expand anytime)
SKILLS: List[str] = [
    "python", "django", "flask", "fastapi",
    "postgresql", "sql", "mongodb",
    "javascript", "typescript", "react", "vue", "angular",
    "html", "css", "tailwind", "bootstrap",
    "rest", "api", "graphql",
    "git", "ci/cd", "docker", "kubernetes",
    "linux", "virtualization",
    "aws", "azure", "gcp",
    "unit testing", "pytest", "automation", "test automation",
    "debugging", "troubleshooting", "wordpress", "react js", "react native",
]


def normalize_text(text: str) -> str:
    text = (text or "").lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_text_from_pdf(file_path: str) -> str:
    parts: List[str] = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            if page_text.strip():
                parts.append(page_text)
    return "\n".join(parts)


def extract_text_from_docx(file_path: str) -> str:
    doc = Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs if (p.text or "").strip()])


def extract_resume_text(file_path: str) -> str:
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    if ext == ".docx":
        return extract_text_from_docx(file_path)
    raise ValueError("Unsupported file format. Please upload PDF or DOCX.")


def find_skills_in_text(text: str, skills: List[str]) -> Set[str]:
    """
    Simple keyword detection:
    - for simple words -> word boundary match
    - for phrases/symbols -> substring match
    """
    found: Set[str] = set()
    text = normalize_text(text)

    for skill in skills:
        s = normalize_text(skill)

        # phrases / symbols => substring
        if any(ch in s for ch in [" ", "/", "-", "."]):
            if s in text:
                found.add(skill)
        else:
            if re.search(rf"\b{re.escape(s)}\b", text):
                found.add(skill)

    return found


def calculate_match(resume_text: str, job_description: str, threshold: float = 70.0) -> Dict:
    resume_text = normalize_text(resume_text)
    jd_text = normalize_text(job_description)

    jd_skills = find_skills_in_text(jd_text, SKILLS)
    resume_skills = find_skills_in_text(resume_text, SKILLS)

    matched = sorted(list(jd_skills.intersection(resume_skills)), key=str.lower)
    missing = sorted(list(jd_skills.difference(resume_skills)), key=str.lower)

    if len(jd_skills) == 0:
        score = 0.0
        meets = False
    else:
        score = (len(matched) / len(jd_skills)) * 100.0
        meets = score >= threshold

    return {
        "score": round(score, 2),
        "meets_requirements": meets,
        "matched_skills": matched,
        "missing_skills": missing,
        "jd_skills": sorted(list(jd_skills), key=str.lower),
        "threshold": threshold,
    }
