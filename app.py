import streamlit as st
from db import init_db
from tools import (resume_analyzer, ats_matcher, career_guidance,
                   interview_sim, resume_builder, analytics)

st.set_page_config(page_title="CareerIQ AI", page_icon="🎯", layout="wide")
init_db()

PAGES = {
    "📄 Resume Analyzer": resume_analyzer,
    "🎯 ATS Job Matcher": ats_matcher,
    "🧭 Career Guidance": career_guidance,
    "🎤 Interview Simulator": interview_sim,
    "🛠️ Resume Builder": resume_builder,
    "📊 Career Analytics": analytics,
}

st.sidebar.title("🎯 CareerIQ AI")
choice = st.sidebar.radio("Tool chuno", list(PAGES.keys()))
PAGES[choice].render()