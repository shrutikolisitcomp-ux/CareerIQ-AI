import re
import streamlit as st
from gemini_client import ask_gemini
from db import log_activity

def _new_question(role, asked):
    return ask_gemini(
        f"Ask ONE interview question for a fresher {role}. "
        f"Do not repeat any of these questions: {asked}. "
        "Reply in English. Output only the question, nothing else.")

def render():
    st.header("🎤 Interview Simulator")
    role = st.text_input("Role you are interviewing for", "Data Analyst")

    if st.button("Start / Restart interview"):
        with st.spinner("Preparing your first question..."):
            st.session_state.iv_history = []
            st.session_state.iv_q = _new_question(role, [])

    if "iv_q" not in st.session_state:
        st.info("Click 'Start / Restart interview' to begin.")
        return

    n = len(st.session_state.iv_history)
    st.subheader(f"Question {n + 1}")
    st.write(st.session_state.iv_q)

    answer = st.text_area("Your answer", key=f"ans_{n}", height=150)

    if st.button("Submit answer"):
        if not answer.strip():
            st.warning("Please write your answer first.")
        else:
            with st.spinner("Evaluating your answer..."):
                feedback = ask_gemini(
                    f"Interview question: {st.session_state.iv_q}\n"
                    f"Candidate answer: {answer}\n\n"
                    "Evaluate like a strict but friendly interviewer. Reply in English. "
                    "Use exactly this format:\n"
                    "SCORE: <number from 0 to 10>\n"
                    "STRENGTHS: ...\n"
                    "IMPROVEMENTS: ...\n"
                    "IDEAL ANSWER: ...")
                match = re.search(r"SCORE:\s*(\d+)", feedback)
                score = int(match.group(1)) if match else None

                st.session_state.iv_history.append(
                    {"q": st.session_state.iv_q, "a": answer, "fb": feedback, "score": score})
                log_activity("Interview Simulator", score * 10 if score is not None else None)

                asked = [h["q"] for h in st.session_state.iv_history]
                st.session_state.iv_q = _new_question(role, asked)
            st.rerun()

    if st.session_state.iv_history:
        st.divider()
        scores = [h["score"] for h in st.session_state.iv_history if h["score"] is not None]
        if scores:
            st.metric("Average score", f"{sum(scores) / len(scores):.1f} / 10")

        st.subheader("Your previous answers")
        for i, h in enumerate(reversed(st.session_state.iv_history)):
            number = len(st.session_state.iv_history) - i
            with st.expander(f"Q{number}: {h['q']}", expanded=(i == 0)):
                st.write("**Your answer:**", h["a"])
                st.markdown(h["fb"])