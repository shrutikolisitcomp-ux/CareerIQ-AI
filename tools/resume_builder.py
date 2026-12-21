from io import BytesIO
import streamlit as st
from docx import Document
from db import log_activity

def _bullets(doc, text):
    for line in text.split("\n"):
        if line.strip():
            doc.add_paragraph(line.strip(), style="List Bullet")

def render():
    st.header("🛠️ Resume Builder")
    st.write("Fill in the form and download a clean, ATS-friendly resume in Word format.")

    name = st.text_input("Full name")
    c1, c2 = st.columns(2)
    email = c1.text_input("Email")
    phone = c2.text_input("Phone")
    location = st.text_input("Location", "Pune, Maharashtra")

    summary = st.text_area("Professional summary", height=100)
    skills = st.text_area("Technical skills (comma separated)", height=80)
    experience = st.text_area("Experience (one bullet per line)", height=120)
    projects = st.text_area("Projects (one bullet per line)", height=120)
    education = st.text_area("Education (one entry per line)", height=80)
    certs = st.text_area("Certifications (one per line)", height=80)

    if st.button("Generate resume"):
        if not name.strip():
            st.warning("Please enter your name.")
            return

        doc = Document()
        doc.add_heading(name, 0)
        contact = " | ".join(x for x in [email, phone, location] if x.strip())
        if contact:
            doc.add_paragraph(contact)

        if summary.strip():
            doc.add_heading("Professional Summary", 1)
            doc.add_paragraph(summary.strip())
        if skills.strip():
            doc.add_heading("Technical Skills", 1)
            doc.add_paragraph(skills.strip())
        if experience.strip():
            doc.add_heading("Work Experience", 1)
            _bullets(doc, experience)
        if projects.strip():
            doc.add_heading("Projects", 1)
            _bullets(doc, projects)
        if education.strip():
            doc.add_heading("Education", 1)
            _bullets(doc, education)
        if certs.strip():
            doc.add_heading("Certifications", 1)
            _bullets(doc, certs)

        buf = BytesIO()
        doc.save(buf)
        st.success("Your resume is ready!")
        st.download_button(
            "⬇️ Download resume (DOCX)",
            data=buf.getvalue(),
            file_name=f"{name.strip().replace(' ', '_')}_resume.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )
        log_activity("Resume Builder")