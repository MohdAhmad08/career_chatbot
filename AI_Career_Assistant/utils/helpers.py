# utils/helpers.py — Text processing utilities

import re
from typing import List


def clean_text(text: str) -> str:
    """Remove excessive whitespace, special chars, and normalize text."""
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)  # remove non-ASCII
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def split_into_chunks(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """Split text into overlapping chunks for embedding."""
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def extract_sections(text: str) -> dict:
    """Try to extract named sections from a resume-like document."""
    sections = {}
    patterns = {
        "education": r"(education|academic|qualification)[^\n]*\n(.*?)(?=\n[A-Z]|\Z)",
        "experience": r"(experience|work history|employment)[^\n]*\n(.*?)(?=\n[A-Z]|\Z)",
        "skills": r"(skills|technical skills|competencies)[^\n]*\n(.*?)(?=\n[A-Z]|\Z)",
        "projects": r"(projects|portfolio)[^\n]*\n(.*?)(?=\n[A-Z]|\Z)",
        "certifications": r"(certifications?|courses?|training)[^\n]*\n(.*?)(?=\n[A-Z]|\Z)",
    }
    for section, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            sections[section] = match.group(2).strip()
    return sections


def format_bullet_list(items: List[str]) -> str:
    """Format a list as bullet points."""
    return "\n".join(f"• {item}" for item in items)


def truncate_text(text: str, max_chars: int = 3000) -> str:
    """Truncate text to fit within LLM context limits."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n\n[...text truncated for context limit...]"


def highlight_skills_in_text(text: str, skills: List[str]) -> str:
    """Return text with skill mentions counted."""
    found = []
    text_lower = text.lower()
    for skill in skills:
        if skill.lower() in text_lower:
            found.append(skill)
    return found
