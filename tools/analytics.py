import streamlit as st
from db import get_activity

def render():
    st.header("📊 Career Analytics")
    df = get_activity()

    if df.empty:
        st.info("No activity yet. Use the other tools first, then come back here.")
        return

    scored = df.dropna(subset=["score"])

    c1, c2, c3 = st.columns(3)
    c1.metric("Total actions", len(df))
    c2.metric("Tools used", df["tool"].nunique())
    c3.metric("Average score", f"{scored['score'].mean():.0f}" if not scored.empty else "-")

    st.subheader("Usage by tool")
    st.bar_chart(df["tool"].value_counts())

    for tool in ["Resume Analyzer", "ATS Matcher", "Interview Simulator"]:
        sub = scored[scored["tool"] == tool]
        if not sub.empty:
            st.subheader(f"{tool}: score trend")
            st.line_chart(sub.set_index("created_at")["score"])

    st.subheader("Recent activity")
    st.dataframe(df.sort_values("id", ascending=False).head(20))