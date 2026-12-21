import re
import pdfplumber

SKILLS = ["python", "sql", "excel", "power bi", "tableau", "pandas", "numpy",
          "matplotlib", "scikit-learn", "machine learning", "statistics",
          "data cleaning", "eda", "dashboard", "dax", "power query", "etl",
          "git", "github", "streamlit", "api", "nlp", "deep learning",
          "data visualization", "mysql", "postgresql", "sqlite", "r",
          "communication", "problem solving", "agile"]

def extract_text(pdf_file) -> str:
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += (page.extract_text() or "") + "\n"
    return text

def extract_skills(text: str) -> list:
    low = text.lower()
    found = []
    for s in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])"
        if re.search(pattern, low):
            found.append(s)
    return found 