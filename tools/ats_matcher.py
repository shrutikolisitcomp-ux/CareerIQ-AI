import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils import extract_text, extract_skills
from db import log_activity

def render():
    st.header("🎯 ATS Job Matcher + Skill Gap")
    file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    jd = st.text_area("Paste the job description here", height=250)

    if st.button("Match my resume"):
        if not file or not jd.strip():
            st.warning("Please upload your resume and paste a job description first.")
            return

        resume_text = extract_text(file)

        # 1) Text similarity (TF-IDF + cosine similarity)
        tfidf = TfidfVectorizer(stop_words="english")
        m = tfidf.fit_transform([resume_text, jd])
        text_score = cosine_similarity(m[0], m[1])[0][0] * 100

        # 2) Skill match
        r_sk = set(extract_skills(resume_text))
        j_sk = set(extract_skills(jd))
        matched = sorted(r_sk & j_sk)
        missing = sorted(j_sk - r_sk)
        skill_pct = (len(matched) / len(j_sk) * 100) if j_sk else 0

        # 3) Final score = 40% text similarity + 60% skill match
        final = round(0.4 * text_score + 0.6 * skill_pct)

        st.metric("ATS Match Score", f"{final}%")
        st.progress(min(final, 100) / 100)
        c1, c2 = st.columns(2)
        c1.metric("Text similarity", f"{text_score:.0f}%")
        c2.metric("Skill match", f"{skill_pct:.0f}%")

        st.subheader("✅ Matched skills")
        st.write(", ".join(matched) if matched else "No matching skills found.")

        st.subheader("❌ Missing skills (skill gap)")
        if missing:
            st.write(", ".join(missing))
            st.info("If you already know these skills, add them to your resume. "
                    "If not, consider learning them.")
        else:
            st.success("No skill gap found. Your resume covers all skills in this job description.")

        log_activity("ATS Matcher", final)