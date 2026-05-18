# resume_analyzer.py — Resume text extraction, skill detection, gap analysis

import os
import re
from typing import List, Tuple, Dict
from io import BytesIO

import PyPDF2
import google.generativeai as genai
from dotenv import load_dotenv

from utils.skill_db import TECH_SKILLS, SOFT_SKILLS, ROLE_TO_SKILLS, get_roles
from utils.helpers import clean_text, truncate_text

load_dotenv()


def extract_text_from_pdf(uploaded_file) -> str:
    """Extract raw text from a PDF file (Streamlit UploadedFile or path)."""
    text = ""
    try:
        if hasattr(uploaded_file, "read"):
            reader = PyPDF2.PdfReader(BytesIO(uploaded_file.read()))
            uploaded_file.seek(0)  # reset for re-use
        else:
            with open(uploaded_file, "rb") as f:
                reader = PyPDF2.PdfReader(f)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        text = f"[Error reading PDF: {e}]"

    return clean_text(text)


def detect_skills(text: str) -> Dict[str, List[str]]:
    """
    Scan resume text for known skills.
    Returns a dict with 'technical' and 'soft' skill lists.
    """
    text_lower = text.lower()
    found_tech = []
    found_soft = []

    for skill in TECH_SKILLS:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_tech.append(skill.title() if len(skill) > 3 else skill.upper())

    for skill in SOFT_SKILLS:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_soft.append(skill.title())

    return {
        "technical": list(dict.fromkeys(found_tech)),  # deduplicate preserving order
        "soft": list(dict.fromkeys(found_soft)),
    }


def identify_missing_skills(detected_skills: List[str], target_role: str) -> List[str]:
    """
    Compare detected skills to requirements for a target role.
    Returns a list of missing skills.
    """
    required = ROLE_TO_SKILLS.get(target_role, [])
    detected_lower = [s.lower() for s in detected_skills]
    missing = [
        skill for skill in required
        if skill.lower() not in detected_lower
    ]
    return missing


def match_roles(detected_skills: List[str]) -> List[Tuple[str, float, int]]:
    """
    Score each role based on how many required skills the candidate has.
    Returns list of (role, match_percentage, matched_count) sorted by match %.
    """
    detected_lower = set(s.lower() for s in detected_skills)
    results = []

    for role, required in ROLE_TO_SKILLS.items():
        if not required:
            continue
        matched = [s for s in required if s.lower() in detected_lower]
        pct = round((len(matched) / len(required)) * 100, 1)
        results.append((role, pct, len(matched)))

    results.sort(key=lambda x: x[1], reverse=True)
    return results


def generate_resume_suggestions(resume_text: str, api_key: str) -> str:
    """Use Gemini to generate structured resume improvement suggestions."""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = f"""
You are an expert career coach and resume specialist.

Analyze the following resume text and provide:
1. **Overall Assessment** (2-3 sentences)
2. **Strengths** (3-5 bullet points)
3. **Areas for Improvement** (3-5 actionable bullet points)
4. **ATS Optimization Tips** (2-3 tips to pass Applicant Tracking Systems)
5. **Recommended Next Steps** (2-3 concrete actions)

Keep your response professional, specific, and actionable.

RESUME TEXT:
{truncate_text(resume_text, 3000)}

Respond in clean, structured markdown format.
"""
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Error generating suggestions: {e}"


def generate_cover_letter(resume_text: str, job_role: str, company: str, api_key: str) -> str:
    """Generate a personalized cover letter using Gemini."""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = f"""
You are a professional career coach. Write a compelling, personalized cover letter for:

Role: {job_role}
Company: {company}

Based on this resume:
{truncate_text(resume_text, 2000)}

The cover letter should:
- Be professional and enthusiastic
- Highlight 3-4 relevant skills/experiences
- Be 3 paragraphs long
- End with a confident call to action

Write only the cover letter text, no extra commentary.
"""
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Error generating cover letter: {e}"


def score_resume(resume_text: str, detected_skills: Dict) -> Dict:
    """Calculate a simple ATS-style score for the resume."""
    score = 0
    breakdown = {}

    # Skills section (40 points)
    tech_count = len(detected_skills.get("technical", []))
    skill_score = min(40, tech_count * 3)
    score += skill_score
    breakdown["Skills Detected"] = f"{skill_score}/40 ({tech_count} technical skills)"

    # Length check (20 points)
    word_count = len(resume_text.split())
    if 300 <= word_count <= 1000:
        length_score = 20
    elif word_count < 300:
        length_score = 10
    else:
        length_score = 15
    score += length_score
    breakdown["Resume Length"] = f"{length_score}/20 ({word_count} words)"

    # Keywords variety (20 points)
    soft_count = len(detected_skills.get("soft", []))
    soft_score = min(20, soft_count * 4)
    score += soft_score
    breakdown["Soft Skills"] = f"{soft_score}/20 ({soft_count} soft skills)"

    # Contact/structure hints (20 points)
    structure_score = 0
    if any(kw in resume_text.lower() for kw in ["email", "@", "phone", "linkedin"]):
        structure_score += 10
    if any(kw in resume_text.lower() for kw in ["experience", "education", "project"]):
        structure_score += 10
    score += structure_score
    breakdown["Resume Structure"] = f"{structure_score}/20"

    return {
        "total": min(100, score),
        "breakdown": breakdown,
        "grade": "A" if score >= 80 else "B" if score >= 60 else "C" if score >= 40 else "D",
    }
