# app.py — AI Career Assistant (Main Streamlit Application)

import os
import sys
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

* { font-family: 'Outfit', sans-serif; }

/* Pure dark background to match Botbuzz UI */
.stApp {
    background-color: #050505;
    background-image: radial-gradient(circle at 50% 0%, rgba(50, 30, 80, 0.15) 0%, transparent 50%);
    min-height: 100vh;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0a0a0a !important;
    border-right: 1px solid rgba(255,255,255,0.05);
}
[data-testid="stSidebar"] * { color: #a1a1aa !important; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { color: #ffffff !important; }

/* Cards matching the sleek Botbuzz design */
.card {
    background-color: rgba(20, 20, 20, 0.8);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 0.75rem 0;
    transition: all 0.3s ease;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.5), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
}
.card:hover { 
    border-color: rgba(255,255,255,0.15); 
    transform: translateY(-2px); 
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.5), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
}

/* Metric cards */
.metric-card {
    background-color: rgba(20, 20, 20, 0.8);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 12px;
    padding: 1.2rem;
    text-align: center;
    transition: all 0.3s ease;
}
.metric-card:hover {
    border-color: rgba(167, 139, 250, 0.3);
}
.metric-number { font-size: 2.2rem; font-weight: 700; color: #ffffff; }
.metric-label { font-size: 0.85rem; color: #a1a1aa; margin-top: 0.25rem; font-weight: 500;}

/* Skill badges */
.skill-badge {
    display: inline-block;
    background-color: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    color: #e4e4e7;
    padding: 0.3rem 0.8rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 500;
    margin: 0.2rem;
}
.skill-badge-missing {
    display: inline-block;
    background-color: rgba(239,68,68,0.1);
    border: 1px solid rgba(239,68,68,0.2);
    color: #fca5a5;
    padding: 0.3rem 0.8rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 500;
    margin: 0.2rem;
}
.skill-badge-soft {
    display: inline-block;
    background-color: rgba(16,185,129,0.1);
    border: 1px solid rgba(16,185,129,0.2);
    color: #6ee7b7;
    padding: 0.3rem 0.8rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 500;
    margin: 0.2rem;
}

/* Hero title */
.hero-title {
    font-size: 3rem;
    font-weight: 700;
    color: #ffffff;
    text-align: left;
    line-height: 1.1;
    letter-spacing: -0.02em;
    margin-bottom: 0.5rem;
}
.hero-sub {
    text-align: left;
    color: #a1a1aa;
    font-size: 1.1rem;
    margin-top: 0.5rem;
    margin-bottom: 2rem;
    font-weight: 400;
}

/* Section headers */
.section-header {
    font-size: 1.25rem;
    font-weight: 600;
    color: #ffffff;
    margin: 1.5rem 0 1rem 0;
    border-left: 3px solid #bca5ff;
    padding-left: 0.75rem;
}

/* Score bar */
.score-bar-bg {
    background: rgba(255,255,255,0.05);
    border-radius: 6px;
    height: 6px;
    width: 100%;
    margin: 0.5rem 0;
    overflow: hidden;
}
.score-bar-fill {
    height: 100%;
    border-radius: 6px;
    background-color: #ffffff;
    transition: width 0.8s ease;
}

/* Chat bubbles */
.chat-user {
    background-color: #27272a;
    color: #ffffff;
    padding: 0.9rem 1.2rem;
    border-radius: 12px;
    margin: 0.5rem 0;
    max-width: 80%;
    margin-left: auto;
    font-size: 0.92rem;
}
.chat-bot {
    background-color: #18181b;
    border: 1px solid rgba(255,255,255,0.05);
    color: #e4e4e7;
    padding: 0.9rem 1.2rem;
    border-radius: 12px;
    margin: 0.5rem 0;
    max-width: 85%;
    font-size: 0.92rem;
    line-height: 1.6;
}

/* Buttons */
.stButton > button {
    background-color: #ffffff !important;
    color: #000000 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    background-color: #e4e4e7 !important;
    transform: translateY(-1px) !important;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    color: #a1a1aa !important;
    font-weight: 500;
    background-color: transparent !important;
}
.stTabs [aria-selected="true"] {
    color: #ffffff !important;
    border-bottom-color: #ffffff !important;
}

/* Text inputs */
.stTextArea textarea, .stTextInput input {
    background-color: #0a0a0a !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: #ffffff !important;
    border-radius: 8px !important;
}
.stSelectbox > div { background-color: #0a0a0a !important; color: #ffffff !important; border: 1px solid rgba(255,255,255,0.1) !important;}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #0a0a0a;
    border: 1px dashed rgba(255,255,255,0.15);
    border-radius: 8px;
    padding: 1rem;
}

/* Expanders */
.streamlit-expanderHeader {
    background-color: #18181b !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    border: 1px solid rgba(255,255,255,0.05) !important;
}

/* Hide Streamlit branding */
#MainMenu, footer { visibility: hidden; }
header { background: transparent; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #000000; }
::-webkit-scrollbar-thumb { background: #27272a; border-radius: 3px; }

/* Grade badge */
.grade-a { color: #ffffff; font-size: 3rem; font-weight: 700; }
.grade-b { color: #ffffff; font-size: 3rem; font-weight: 700; }
.grade-c { color: #ffffff; font-size: 3rem; font-weight: 700; }
.grade-d { color: #ffffff; font-size: 3rem; font-weight: 700; }

/* Divider */
.custom-divider {
    border: none;
    height: 1px;
    background-color: rgba(255,255,255,0.08);
    margin: 1.5rem 0;
}
</style>
""", unsafe_allow_html=True)


# ─── Session State Init ───────────────────────────────────────────────────────
def init_session():
    defaults = {
        "chat_history": [],
        "resume_text": "",
        "resume_skills": {"technical": [], "soft": []},
        "vectorstore_db": None,
        "indexed_files": [],
        "interview_questions": "",
        "api_key": os.getenv("GEMINI_API_KEY", ""),
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_session()

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1rem 0;'>
        <div style='font-size:2.5rem;'>🚀</div>
        <div style='font-size:1.2rem; font-weight:700; color:#a78bfa;'>AI Career Assistant</div>
        <div style='font-size:0.75rem; color:#64748b; margin-top:0.2rem;'>Powered by Gemini + RAG</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.selectbox(
        "📍 Navigate",
        ["🏠 Home", "📄 Resume Analyzer", "💬 Career Chatbot",
         "💼 Job Recommendations", "🎤 Interview Prep", "📚 Knowledge Base"],
        label_visibility="collapsed",
    )

    st.markdown("---")

    # Status indicators
    st.markdown("**📊 Session Status**")
    resume_status = "✅ Loaded" if st.session_state.resume_text else "⭕ Not uploaded"
    kb_status = f"✅ {len(st.session_state.indexed_files)} file(s)" if st.session_state.indexed_files else "⭕ Empty"
    st.markdown(f"- Resume: {resume_status}")
    st.markdown(f"- Knowledge Base: {kb_status}")

    if st.session_state.resume_skills["technical"]:
        st.markdown(f"- Skills Found: **{len(st.session_state.resume_skills['technical'])}**")

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.7rem; color:#475569; text-align:center;'>
    Built with Streamlit · LangChain · FAISS<br>Gemini 1.5 Flash · HuggingFace
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# PAGE 1 — HOME
# ══════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.markdown('<div class="hero-title">🚀 AI Career Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Your intelligent career companion powered by LLM + RAG</div>', unsafe_allow_html=True)
    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card"><div class="metric-number">5</div><div class="metric-label">Core Features</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><div class="metric-number">12+</div><div class="metric-label">Job Roles</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><div class="metric-number">100+</div><div class="metric-label">Skills Tracked</div></div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card"><div class="metric-number">RAG</div><div class="metric-label">Powered AI</div></div>', unsafe_allow_html=True)

    st.markdown('<br>', unsafe_allow_html=True)

    features = [
        ("📄", "Resume Analyzer", "Upload your PDF resume. Get ATS score, skill detection, gap analysis, and AI-powered improvement tips."),
        ("💬", "Career Chatbot", "Ask any career question. Our RAG chatbot retrieves knowledge from your uploaded documents + Gemini AI."),
        ("💼", "Job Recommendations", "Discover matching roles based on your skills. Get a personalized learning roadmap for your dream job."),
        ("🎤", "Interview Prep", "Generate role-specific interview questions. Practice mock answers and get AI feedback instantly."),
        ("📚", "Knowledge Base", "Upload resumes, guides, company docs as PDFs. The AI learns from them to give personalized answers."),
    ]

    col_left, col_right = st.columns(2)
    for i, (icon, title, desc) in enumerate(features):
        target = col_left if i % 2 == 0 else col_right
        with target:
            st.markdown(f"""
            <div class="card">
                <div style="font-size:1.8rem;">{icon}</div>
                <div style="font-size:1.05rem; font-weight:700; color:#e2e8f0; margin:0.4rem 0;">{title}</div>
                <div style="font-size:0.85rem; color:#94a3b8; line-height:1.6;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div class="card" style="background:linear-gradient(135deg,rgba(99,102,241,0.15),rgba(139,92,246,0.15));">
        <div style="font-size:1rem; font-weight:600; color:#a78bfa; margin-bottom:0.75rem;">⚡ Quick Start Guide</div>
        <div style="color:#94a3b8; font-size:0.88rem; line-height:2;">
        <b style="color:#e2e8f0;">Step 1:</b> Go to <b>Resume Analyzer</b> → upload your PDF resume<br>
        <b style="color:#e2e8f0;">Step 2:</b> Explore <b>Job Recommendations</b> based on your skills<br>
        <b style="color:#e2e8f0;">Step 3:</b> Upload career PDFs in <b>Knowledge Base</b> for RAG<br>
        <b style="color:#e2e8f0;">Step 4:</b> Ask questions in the <b>Career Chatbot</b><br>
        <b style="color:#e2e8f0;">Step 5:</b> Prepare for interviews in <b>Interview Prep</b>
        </div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------------------
# PAGE 2 � RESUME ANALYZER
# --------------------------------------------------------------
elif page == "📄 Resume Analyzer":
    from resume_analyzer import (
        extract_text_from_pdf, detect_skills,
        identify_missing_skills, match_roles,
        generate_resume_suggestions, score_resume,
        generate_cover_letter,
    )
    from utils.skill_db import get_roles

    st.markdown('<div class="hero-title">?? Resume Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Upload your resume and get AI-powered insights</div>', unsafe_allow_html=True)
    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    uploaded_resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"], key="resume_upload")

    if uploaded_resume:
        with st.spinner("?? Extracting resume text..."):
            resume_text = extract_text_from_pdf(uploaded_resume)
            st.session_state.resume_text = resume_text
            skills = detect_skills(resume_text)
            st.session_state.resume_skills = skills
            score_data = score_resume(resume_text, skills)

        st.success("? Resume loaded successfully!")

        tab1, tab2, tab3, tab4 = st.tabs(["?? ATS Score", "??? Skills", "?? Gap Analysis", "?? AI Suggestions"])

        with tab1:
            c1, c2, c3 = st.columns([1, 1, 2])
            grade_color = {"A": "#34d399", "B": "#60a5fa", "C": "#fbbf24", "D": "#f87171"}
            color = grade_color.get(score_data["grade"], "#a78bfa")
            with c1:
                st.markdown(f"""
                <div class="metric-card">
                    <div style="font-size:3rem;font-weight:800;color:{color};">{score_data['grade']}</div>
                    <div class="metric-label">ATS Grade</div>
                </div>""", unsafe_allow_html=True)
            with c2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-number">{score_data['total']}</div>
                    <div class="metric-label">Score / 100</div>
                </div>""", unsafe_allow_html=True)
            with c3:
                st.markdown('<div class="section-header">Score Breakdown</div>', unsafe_allow_html=True)
                for label, val in score_data["breakdown"].items():
                    parts = val.split("/")
                    if len(parts) == 2:
                        num = int(parts[0])
                        den = int(parts[1].split()[0])
                        pct = int((num / den) * 100)
                        st.markdown(f"**{label}** � {val}")
                        st.markdown(f'<div class="score-bar-bg"><div class="score-bar-fill" style="width:{pct}%;"></div></div>', unsafe_allow_html=True)

        with tab2:
            c1, c2 = st.columns(2)
            with c1:
                st.markdown('<div class="section-header">??? Technical Skills</div>', unsafe_allow_html=True)
                if skills["technical"]:
                    badges = " ".join([f'<span class="skill-badge">{s}</span>' for s in skills["technical"]])
                    st.markdown(badges, unsafe_allow_html=True)
                    st.markdown(f"<br><small style='color:#64748b;'>Total: {len(skills['technical'])} technical skills found</small>", unsafe_allow_html=True)
                else:
                    st.warning("No technical skills detected. Ensure your resume uses clear skill names.")
            with c2:
                st.markdown('<div class="section-header">?? Soft Skills</div>', unsafe_allow_html=True)
                if skills["soft"]:
                    badges = " ".join([f'<span class="skill-badge-soft">{s}</span>' for s in skills["soft"]])
                    st.markdown(badges, unsafe_allow_html=True)
                else:
                    st.info("No common soft skills detected.")

            st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
            st.markdown('<div class="section-header">?? Role Match Scores</div>', unsafe_allow_html=True)
            matches = match_roles(skills["technical"])
            top5 = matches[:5]
            for role, pct, matched in top5:
                st.markdown(f"**{role}** � {pct}% match ({matched} skills)")
                st.markdown(f'<div class="score-bar-bg"><div class="score-bar-fill" style="width:{pct}%;"></div></div>', unsafe_allow_html=True)

        with tab3:
            st.markdown('<div class="section-header">?? Skill Gap Analysis</div>', unsafe_allow_html=True)
            target_role = st.selectbox("Select Target Role", get_roles(), key="gap_role")
            if target_role:
                missing = identify_missing_skills(skills["technical"], target_role)
                if missing:
                    st.markdown(f"**Missing {len(missing)} skills for {target_role}:**")
                    badges = " ".join([f'<span class="skill-badge-missing">{s}</span>' for s in missing])
                    st.markdown(badges, unsafe_allow_html=True)
                else:
                    st.success(f"?? You have all key skills for {target_role}!")

        with tab4:
            if not st.session_state.api_key:
                st.warning("?? Please add your Gemini API key in the sidebar.")
            else:
                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    if st.button("?? Generate AI Suggestions", key="gen_suggestions"):
                        with st.spinner("Analyzing with Gemini..."):
                            suggestions = generate_resume_suggestions(resume_text, st.session_state.api_key)
                        st.markdown(suggestions)
                with col_btn2:
                    st.markdown("**Cover Letter Generator**")
                    job_role_cl = st.text_input("Job Role", "Software Engineer", key="cl_role")
                    company_cl = st.text_input("Company Name", "Google", key="cl_company")
                    if st.button("?? Generate Cover Letter", key="gen_cover"):
                        with st.spinner("Writing your cover letter..."):
                            cl = generate_cover_letter(resume_text, job_role_cl, company_cl, st.session_state.api_key)
                        st.text_area("Your Cover Letter", cl, height=300, key="cl_output")
    else:
        st.markdown("""
        <div class="card" style="text-align:center; padding:3rem;">
            <div style="font-size:4rem;">??</div>
            <div style="font-size:1.2rem;color:#e2e8f0;margin:1rem 0;">Upload your resume to get started</div>
            <div style="color:#64748b;font-size:0.85rem;">Supports PDF format � Instant analysis � ATS scoring</div>
        </div>""", unsafe_allow_html=True)


# --------------------------------------------------------------
# PAGE 3 � CAREER CHATBOT
# --------------------------------------------------------------
elif page == "💬 Career Chatbot":
    from chatbot import chat_with_context, chat_without_context, CAREER_SYSTEM_PROMPT
    from rag_pipeline import get_embeddings, load_vectorstore, similarity_search, vectorstore_exists
    from resume_analyzer import extract_text_from_pdf

    st.markdown('<div class="hero-title">?? Career Chatbot</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Ask anything about your career, skills, or job market</div>', unsafe_allow_html=True)
    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    use_rag = st.toggle("?? Use Knowledge Base (RAG)", value=True, help="Retrieve context from uploaded PDFs")
    use_resume = st.toggle("📄 Personalize with my Resume", value=True, help="Use your uploaded CV for tailored answers")

    col_chat, col_info = st.columns([3, 1])

    with col_info:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("**📄 Your CV**")
        if st.session_state.resume_text:
            st.success("CV is loaded and active!")
        
        chat_resume = st.file_uploader("Upload or update CV", type=["pdf"], key="chat_cv", label_visibility="collapsed")
        if chat_resume:
            with st.spinner("Processing..."):
                st.session_state.resume_text = extract_text_from_pdf(chat_resume)
                st.success("CV loaded!")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("**?? Example Questions**")
        examples = [
            "Which roles fit my skills?",
            "How do I transition to ML?",
            "What skills should I learn for Data Science?",
            "How to improve my resume?",
            "Suggest a learning roadmap for AI Engineer",
            "What are top Python frameworks?",
        ]
        for q in examples:
            if st.button(q, key=f"ex_{q[:15]}"):
                st.session_state["prefill_query"] = q
        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("??? Clear Chat", key="clear_chat"):
            st.session_state.chat_history = []
            st.rerun()

    with col_chat:
        # Display chat history
        for user_msg, bot_msg in st.session_state.chat_history:
            st.markdown(f'<div class="chat-user">?? {user_msg}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="chat-bot">?? {bot_msg}</div>', unsafe_allow_html=True)

        prefill = st.session_state.pop("prefill_query", "") if "prefill_query" in st.session_state else ""
        user_input = st.text_input(
            "Ask your career question...",
            value=prefill,
            placeholder="e.g. What skills do I need for a Data Science role?",
            key="chat_input",
        )

        if st.button("Send ?", key="send_btn") and user_input.strip():
            if not st.session_state.api_key:
                st.error("?? Please add your Gemini API key in the sidebar.")
            else:
                with st.spinner("?? Thinking..."):
                    context_docs = []
                    if use_rag and vectorstore_exists():
                        try:
                            embeddings = get_embeddings()
                            db = load_vectorstore(embeddings)
                            if db:
                                context_docs = similarity_search(db, user_input, k=4)
                        except Exception as e:
                            st.warning(f"RAG retrieval warning: {e}")

                    custom_prompt = CAREER_SYSTEM_PROMPT
                    if use_resume and st.session_state.resume_text:
                        custom_prompt += f"\n\nUSER'S CURRENT RESUME:\n{st.session_state.resume_text[:2000]}\n\nPlease tailor all advice, recommendations, and insights to the candidate's actual background provided above."

                    response = chat_with_context(
                        user_input,
                        context_docs,
                        st.session_state.chat_history,
                        st.session_state.api_key,
                        system_prompt=custom_prompt
                    )

                st.session_state.chat_history.append((user_input, response))
                st.rerun()


# --------------------------------------------------------------
# PAGE 4 � JOB RECOMMENDATIONS
# --------------------------------------------------------------
elif page == "💼 Job Recommendations":
    from resume_analyzer import match_roles, identify_missing_skills
    from utils.skill_db import get_roles, get_skills_for_role, get_roadmap_for_role, ROLE_ROADMAP
    from chatbot import chat_without_context

    st.markdown('<div class="hero-title">?? Job Recommendations</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Discover roles that match your skills and get a roadmap</div>', unsafe_allow_html=True)
    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    if not st.session_state.resume_skills["technical"]:
        st.info("?? Upload your resume in the **Resume Analyzer** page first to get personalized recommendations.")
        st.markdown("Or explore roles manually below:")
        manual_skills = st.text_input("Enter your skills (comma-separated)", placeholder="Python, Machine Learning, SQL, Docker")
        if manual_skills:
            skill_list = [s.strip() for s in manual_skills.split(",") if s.strip()]
            st.session_state.resume_skills["technical"] = skill_list

    detected = st.session_state.resume_skills["technical"]

    if detected:
        matches = match_roles(detected)

        st.markdown(f'<div class="section-header">?? Top Role Matches for Your Profile</div>', unsafe_allow_html=True)

        top_matches = matches[:6]
        cols = st.columns(3)
        for i, (role, pct, matched) in enumerate(top_matches):
            bar_color = "#34d399" if pct >= 70 else "#60a5fa" if pct >= 40 else "#f59e0b"
            with cols[i % 3]:
                st.markdown(f"""
                <div class="card" style="text-align:center;">
                    <div style="font-size:1rem;font-weight:700;color:#e2e8f0;">{role}</div>
                    <div style="font-size:2rem;font-weight:800;color:{bar_color};margin:0.5rem 0;">{pct}%</div>
                    <div style="font-size:0.8rem;color:#94a3b8;">match � {matched} skills</div>
                    <div class="score-bar-bg" style="margin-top:0.5rem;">
                        <div class="score-bar-fill" style="width:{pct}%;background:{bar_color};"></div>
                    </div>
                </div>""", unsafe_allow_html=True)

        st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">??? Learning Roadmap</div>', unsafe_allow_html=True)

        selected_role = st.selectbox("Choose a role to view its roadmap", get_roles(), key="roadmap_role")
        if selected_role:
            c1, c2 = st.columns([1, 1])
            with c1:
                st.markdown(f"**Required Skills for {selected_role}:**")
                req_skills = get_skills_for_role(selected_role)
                detected_lower = set(s.lower() for s in detected)
                for skill in req_skills:
                    icon = "?" if skill.lower() in detected_lower else "?"
                    st.markdown(f"{icon} {skill}")

            with c2:
                st.markdown(f"**?? Roadmap Steps:**")
                roadmap = get_roadmap_for_role(selected_role)
                for step in roadmap:
                    st.markdown(f"""
                    <div class="card" style="padding:0.75rem 1rem; margin:0.4rem 0;">
                        <span style="color:#a78bfa; font-size:0.88rem;">{step}</span>
                    </div>""", unsafe_allow_html=True)

        if st.session_state.api_key:
            st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
            st.markdown('<div class="section-header">?? AI Career Advice</div>', unsafe_allow_html=True)
            if st.button("Generate Personalized Career Advice", key="gen_career_advice"):
                skills_str = ", ".join(detected[:20])
                query = f"My skills are: {skills_str}. What career path should I pursue and what should I learn next?"
                with st.spinner("Getting AI advice..."):
                    advice = chat_without_context(query, [], st.session_state.api_key)
                st.markdown(advice)


# --------------------------------------------------------------
# PAGE 5 � INTERVIEW PREP
# --------------------------------------------------------------
elif page == "🎤 Interview Prep":
    from chatbot import generate_interview_questions, evaluate_answer
    from utils.skill_db import get_roles

    st.markdown('<div class="hero-title">?? Interview Preparation</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Generate questions, practice answers, get AI feedback</div>', unsafe_allow_html=True)
    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    if not st.session_state.api_key:
        st.error("?? Please add your Gemini API key in the sidebar to use Interview Prep.")
    else:
        tab_gen, tab_mock = st.tabs(["?? Generate Questions", "?? Mock Interview"])

        with tab_gen:
            c1, c2, c3 = st.columns(3)
            with c1:
                interview_role = st.selectbox("Target Role", get_roles(), key="interview_role")
            with c2:
                experience = st.selectbox("Experience Level", ["Fresher (0-1 yr)", "Mid-level (2-4 yrs)", "Senior (5+ yrs)"], key="exp_level")
            with c3:
                q_type = st.selectbox("Question Type", ["both", "hr", "technical"], key="q_type")

            detected_skills = st.session_state.resume_skills.get("technical", [])
            extra_skills = st.text_input("Add extra skills (optional)", placeholder="e.g. FastAPI, Redis", key="extra_skills")
            if extra_skills:
                extra = [s.strip() for s in extra_skills.split(",")]
                detected_skills = list(set(detected_skills + extra))

            if st.button("? Generate Interview Questions", key="gen_questions"):
                with st.spinner(f"Generating {q_type} questions for {interview_role}..."):
                    questions = generate_interview_questions(
                        role=interview_role,
                        skills=detected_skills,
                        experience_level=experience,
                        api_key=st.session_state.api_key,
                        question_type=q_type,
                    )
                    st.session_state.interview_questions = questions

            if st.session_state.interview_questions:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown(st.session_state.interview_questions)
                st.markdown("</div>", unsafe_allow_html=True)

                st.download_button(
                    "?? Download Questions",
                    st.session_state.interview_questions,
                    file_name=f"{interview_role}_interview_questions.md",
                    mime="text/markdown",
                    key="download_questions",
                )

        with tab_mock:
            st.markdown('<div class="section-header">?? Mock Interview Mode</div>', unsafe_allow_html=True)
            st.markdown("Practice answering questions and get instant AI feedback.")

            mock_role = st.selectbox("Role", get_roles(), key="mock_role")
            mock_question = st.text_area(
                "Interview Question",
                placeholder='e.g. "Tell me about yourself" or "Explain the difference between ML and DL"',
                height=100, key="mock_question"
            )
            candidate_answer = st.text_area(
                "Your Answer",
                placeholder="Type your answer here as you would say it in an interview...",
                height=150, key="mock_answer"
            )

            if st.button("?? Evaluate My Answer", key="eval_answer"):
                if mock_question.strip() and candidate_answer.strip():
                    with st.spinner("Evaluating your answer..."):
                        feedback = evaluate_answer(
                            question=mock_question,
                            candidate_answer=candidate_answer,
                            role=mock_role,
                            api_key=st.session_state.api_key,
                        )
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.markdown("### ?? AI Evaluation Feedback")
                    st.markdown(feedback)
                    st.markdown("</div>", unsafe_allow_html=True)
                else:
                    st.warning("Please enter both a question and your answer.")


# --------------------------------------------------------------
# PAGE 6 � KNOWLEDGE BASE
# --------------------------------------------------------------
elif page == "📚 Knowledge Base":
    from rag_pipeline import (
        ingest_uploaded_pdfs, load_vectorstore,
        get_embeddings, vectorstore_exists,
        similarity_search,
    )

    st.markdown('<div class="hero-title">?? Knowledge Base</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">Upload PDFs to power the RAG chatbot with your own documents</div>', unsafe_allow_html=True)
    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)

    c1, c2 = st.columns([3, 2])

    with c1:
        st.markdown('<div class="section-header">?? Upload Documents</div>', unsafe_allow_html=True)
        uploaded_pdfs = st.file_uploader(
            "Upload PDFs (resumes, guides, company docs, interview notes)",
            type=["pdf"],
            accept_multiple_files=True,
            key="kb_upload",
        )

        if uploaded_pdfs and st.button("?? Index Documents", key="index_btn"):
            with st.spinner(f"Indexing {len(uploaded_pdfs)} document(s)... This may take a minute."):
                try:
                    db = ingest_uploaded_pdfs(uploaded_pdfs)
                    st.session_state.vectorstore_db = db
                    for f in uploaded_pdfs:
                        if f.name not in st.session_state.indexed_files:
                            st.session_state.indexed_files.append(f.name)
                    st.success(f"? Successfully indexed {len(uploaded_pdfs)} document(s)!")
                    st.balloons()
                except Exception as e:
                    st.error(f"? Indexing failed: {e}")

        # Auto-load existing vectorstore
        if vectorstore_exists() and st.session_state.vectorstore_db is None:
            try:
                embeddings = get_embeddings()
                st.session_state.vectorstore_db = load_vectorstore(embeddings)
                st.info("?? Existing knowledge base loaded from disk.")
            except Exception:
                pass

    with c2:
        st.markdown('<div class="section-header">?? Indexed Documents</div>', unsafe_allow_html=True)
        if st.session_state.indexed_files:
            for fname in st.session_state.indexed_files:
                st.markdown(f"""
                <div class="card" style="padding:0.75rem 1rem; margin:0.3rem 0;">
                    <span style="color:#a78bfa;">??</span>
                    <span style="color:#e2e8f0; margin-left:0.5rem; font-size:0.88rem;">{fname}</span>
                </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="card" style="text-align:center; padding:2rem;">
                <div style="font-size:2.5rem;">??</div>
                <div style="color:#64748b; font-size:0.88rem; margin-top:0.5rem;">No documents indexed yet</div>
            </div>""", unsafe_allow_html=True)

        kb_status = "?? Active" if vectorstore_exists() else "?? Empty"
        st.markdown(f"""
        <div class="metric-card" style="margin-top:1rem;">
            <div style="font-size:1.5rem;">{kb_status}</div>
            <div class="metric-label">Knowledge Base Status</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-header">?? Test Knowledge Base</div>', unsafe_allow_html=True)

    test_query = st.text_input("Search your knowledge base", placeholder="e.g. machine learning experience", key="kb_test")
    if st.button("Search", key="kb_search") and test_query:
        if st.session_state.vectorstore_db:
            with st.spinner("Searching..."):
                results = similarity_search(st.session_state.vectorstore_db, test_query, k=3)
            if results:
                for i, doc in enumerate(results, 1):
                    source = doc.metadata.get("source", "Unknown")
                    st.markdown(f"""
                    <div class="card">
                        <div style="color:#a78bfa; font-size:0.8rem; margin-bottom:0.5rem;">
                            ?? Source: {source} | Match #{i}
                        </div>
                        <div style="color:#e2e8f0; font-size:0.88rem; line-height:1.6;">
                            {doc.page_content[:400]}...
                        </div>
                    </div>""", unsafe_allow_html=True)
            else:
                st.info("No results found.")
        else:
            st.warning("Please index documents first.")

    st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div class="card" style="background:linear-gradient(135deg,rgba(99,102,241,0.1),rgba(139,92,246,0.1));">
        <div style="font-size:1rem;font-weight:600;color:#a78bfa;margin-bottom:0.75rem;">?? What to Upload</div>
        <div style="color:#94a3b8;font-size:0.85rem;line-height:2;">
            ?? <b style="color:#e2e8f0;">Your Resume</b> � for personalized Q&amp;A about your background<br>
            ?? <b style="color:#e2e8f0;">Interview Guides</b> � company-specific or role-specific prep material<br>
            ??? <b style="color:#e2e8f0;">Job Descriptions</b> � to get gap analysis against a specific JD<br>
            ?? <b style="color:#e2e8f0;">Placement Notes</b> � college or bootcamp placement material<br>
            ?? <b style="color:#e2e8f0;">Company Guides</b> � research material for target companies
        </div>
    </div>""", unsafe_allow_html=True)

