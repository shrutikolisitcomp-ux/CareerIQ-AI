import re
import streamlit as st
from utils import extract_text
from gemini_client import ask_gemini
from db import log_activity

SECTIONS = ["summary", "skills", "experience", "projects", "education", "certifications"]
ACTION_VERBS = ["developed", "built", "designed", "analyzed", "created", "implemented",
                "improved", "automated", "optimized", "integrated", "performed", "led"]

def render():
    st.header("📄 Resume Analyzer")
    file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    if not file:
        return

    text = extract_text(file)
    low = text.lower()
    score, tips = 0, []

    # 1) Sections (40 marks)
    found = [s for s in SECTIONS if s in low]
    missing = [s for s in SECTIONS if s not in low]
    score += len(found) / len(SECTIONS) * 40
    if missing:
        tips.append(f"Consider adding these sections: {', '.join(missing)}")

    # 2) Contact info (20 marks)
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text): score += 10
    else: tips.append("Email address is missing")
    if re.search(r"\+?\d[\d\s-]{8,}\d", text): score += 10
    else: tips.append("Phone number is missing")

    # 3) Action verbs (20 marks)
    verbs = sum(low.count(v) for v in ACTION_VERBS)
    score += min(verbs, 10) * 2
    if verbs < 6:
        tips.append("Start bullet points with action verbs like 'Developed', 'Built', 'Analyzed'")

    # 4) Length (20 marks)
    words = len(text.split())
    if 250 <= words <= 800: score += 20
    else: tips.append(f"Your resume has {words} words. Aim for 250-800 words")

    score = round(score)
    col1, col2 = st.columns(2)
    col1.metric("Resume Score", f"{score}/100")
    col2.metric("Word Count", words)
    st.progress(score / 100)

    st.subheader("Improvement tips")
    for t in tips:
        st.write("•", t)
    if not tips:
        st.success("Great structure! No major issues found.")

    if st.session_state.get("last_logged_resume") != file.name:
        log_activity("Resume Analyzer", score)
        st.session_state["last_logged_resume"] = file.name

    if st.button("🤖 Get detailed AI feedback"):
        with st.spinner("Gemini is analyzing your resume..."):
            st.markdown(ask_gemini(
                "You are an ATS and resume expert. Review this resume for a fresher "
                "Data Analyst role. Reply in English only. Give: 3 strengths, "
                "3 weaknesses, 3 specific improvements. Be concise.\n\n"
                f"RESUME:\n{text[:6000]}"))