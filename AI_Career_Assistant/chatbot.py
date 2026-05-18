# chatbot.py — Conversational RAG chain with Gemini

import os
from typing import List, Tuple, Optional

import google.generativeai as genai
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

# ─── System Prompts ───────────────────────────────────────────────────────────

CAREER_SYSTEM_PROMPT = """
You are CareerBot — an expert AI Career Assistant powered by RAG (Retrieval-Augmented Generation).

Your expertise includes:
• Resume analysis and improvement
• Career path guidance and transitions
• Job market insights and role recommendations
• Skill gap analysis and learning roadmaps
• Interview preparation (HR + Technical)
• Industry trends and salary insights

Guidelines:
1. Always be professional, encouraging, and specific.
2. When context is provided from documents, prioritize that information.
3. If asked about skills or roles, give concrete, actionable advice.
4. For interview questions, tailor them to the specific role.
5. If you don't know something, say so honestly.
6. Keep responses well-structured with bullet points or numbered lists where helpful.
"""

INTERVIEW_SYSTEM_PROMPT = """
You are an expert technical interviewer and HR professional with 15+ years of experience.

You help candidates prepare for interviews by:
• Generating realistic interview questions (HR + Technical)
• Providing model answers and evaluation criteria
• Simulating a mock interview experience
• Giving feedback on candidate responses

Keep questions relevant, challenging, and role-specific.
"""


# ─── Core Gemini Chat ─────────────────────────────────────────────────────────

def get_gemini_model(api_key: str, system_prompt: str = CAREER_SYSTEM_PROMPT):
    """Configure and return a Gemini GenerativeModel."""
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=system_prompt,
    )


def chat_with_context(
    query: str,
    context_docs: List[Document],
    chat_history: List[Tuple[str, str]],
    api_key: str,
    system_prompt: str = CAREER_SYSTEM_PROMPT,
) -> str:
    """
    Send a query to Gemini with retrieved context and conversation history.

    Args:
        query: User's question
        context_docs: Retrieved documents from FAISS
        chat_history: List of (user_msg, assistant_msg) tuples
        api_key: Gemini API key
        system_prompt: System instruction for the model

    Returns:
        AI response string
    """
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=system_prompt,
        )

        # Build context string from retrieved docs
        context_text = ""
        if context_docs:
            context_parts = []
            for i, doc in enumerate(context_docs, 1):
                source = doc.metadata.get("source", "Document")
                source_name = os.path.basename(source) if source else "Knowledge Base"
                context_parts.append(f"[Source {i}: {source_name}]\n{doc.page_content}")
            context_text = "\n\n---\n\n".join(context_parts)

        # Build history string
        history_text = ""
        if chat_history:
            recent = chat_history[-4:]  # last 4 exchanges to keep context fresh
            for user_msg, bot_msg in recent:
                history_text += f"User: {user_msg}\nAssistant: {bot_msg}\n\n"

        # Build the full prompt
        full_prompt = ""
        if history_text:
            full_prompt += f"CONVERSATION HISTORY:\n{history_text}\n"
        if context_text:
            full_prompt += f"RELEVANT KNOWLEDGE BASE CONTEXT:\n{context_text}\n\n"
        full_prompt += f"USER QUESTION: {query}"

        response = model.generate_content(full_prompt)
        return response.text

    except Exception as e:
        return f"❌ Error: {str(e)}\n\nPlease check your API key and try again."


def chat_without_context(
    query: str,
    chat_history: List[Tuple[str, str]],
    api_key: str,
    system_prompt: str = CAREER_SYSTEM_PROMPT,
) -> str:
    """Chat with Gemini using only conversation history (no RAG retrieval)."""
    return chat_with_context(query, [], chat_history, api_key, system_prompt)


# ─── Interview Prep ────────────────────────────────────────────────────────────

def generate_interview_questions(
    role: str,
    skills: List[str],
    experience_level: str,
    api_key: str,
    question_type: str = "both",
) -> str:
    """
    Generate interview questions for a given role and skill set.

    Args:
        role: Target job role
        skills: List of candidate's skills
        experience_level: "fresher", "mid-level", or "senior"
        api_key: Gemini API key
        question_type: "hr", "technical", or "both"
    """
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=INTERVIEW_SYSTEM_PROMPT,
        )

        skills_str = ", ".join(skills[:15]) if skills else "general software skills"

        type_instructions = {
            "hr": "Generate 8 HR/behavioral interview questions.",
            "technical": "Generate 8 technical interview questions.",
            "both": "Generate 5 HR/behavioral questions AND 8 technical questions.",
        }

        prompt = f"""
Role: {role}
Experience Level: {experience_level}
Candidate Skills: {skills_str}

{type_instructions.get(question_type, type_instructions["both"])}

For each question:
- Write the question clearly
- Add a brief "What interviewers look for:" note (1 line)
- For technical questions, add "Example good answer hint:" (1-2 lines)

Format with clear headings and numbered questions.
"""
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ Error generating questions: {e}"


def evaluate_answer(
    question: str,
    candidate_answer: str,
    role: str,
    api_key: str,
) -> str:
    """Evaluate a candidate's interview answer and provide feedback."""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=INTERVIEW_SYSTEM_PROMPT,
        )

        prompt = f"""
Role being interviewed for: {role}

Interview Question: {question}

Candidate's Answer: {candidate_answer}

Evaluate this answer and provide:
1. **Score**: X/10
2. **What was good**: (2-3 points)
3. **What could be improved**: (2-3 points)
4. **Model Answer**: A brief example of an ideal response
5. **Tip**: One actionable tip for improvement

Be constructive, honest, and encouraging.
"""
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ Error evaluating answer: {e}"


def get_career_advice(
    resume_text: str,
    user_query: str,
    api_key: str,
) -> str:
    """Get specific career advice based on resume content."""
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=CAREER_SYSTEM_PROMPT,
        )

        prompt = f"""
Based on the candidate's resume below, answer their career question.

RESUME SUMMARY:
{resume_text[:2000]}

CAREER QUESTION:
{user_query}

Provide specific, actionable advice based on their actual background.
"""
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ Error: {e}"
