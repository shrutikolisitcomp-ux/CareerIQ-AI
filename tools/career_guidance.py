import streamlit as st
from gemini_client import ask_gemini
from db import log_activity

def render():
    st.header("🧭 Career Guidance")
    st.write("Tell us about yourself and get a personalized career roadmap.")

    skills = st.text_input("Your skills (comma separated)", "SQL, Python, Power BI, Excel")
    interests = st.text_input("Your interests", "Data analysis, dashboards")
    level = st.selectbox("Experience level", ["Fresher", "1-2 years", "3+ years"])
    goal = st.text_input("Target role", "Data Analyst")

    if st.button("Generate my roadmap"):
        if not skills.strip() or not goal.strip():
            st.warning("Please enter your skills and target role.")
            return

        with st.spinner("Creating your roadmap..."):
            prompt = f"""You are an experienced career counselor in India.
Reply in English only.

Skills: {skills}
Interests: {interests}
Experience level: {level}
Target role: {goal}

Give a practical, concise answer with these sections:
1. Suitable job roles
2. Skills to learn next (in priority order)
3. A 3-month learning roadmap (month by month)
4. 3 portfolio project ideas
5. Interview preparation tips"""
            answer = ask_gemini(prompt)

        st.markdown(answer)
        log_activity("Career Guidance")