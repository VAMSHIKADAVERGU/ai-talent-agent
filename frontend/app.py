import streamlit as st
import pandas as pd
import sys, os
import matplotlib.pyplot as plt
from backend.resume_parser import extract_skills_from_resume

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.matching import calculate_match_score, explain_match
from backend.interest_agent import get_interest_score
from backend.resume_parser import extract_skills_from_resume

st.set_page_config(page_title="AI Talent Agent", layout="wide")

st.title("🤖 AI-Powered Talent Scouting & Engagement Agent")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    name, skills = extract_skills_from_resume(uploaded_file)

    resume_candidate = {
        "name": name,
        "skills": ",".join(skills),
        "experience": 3
    }
    st.write("candidate name:", name)
    st.write("Extracted Skills:", skills)
jd = st.text_area("Paste Job Description here")

if st.button("Find Best Candidates"):

    df = pd.read_csv("data/candidates.csv")
    candidates = df.to_dict(orient="records")

    if uploaded_file:
        name, skills = extract_skills_from_resume(uploaded_file)

        resume_candidate = {
            "name": "Uploaded Resume Candidate",
         "skills": ",".join(skills),
         "experience": 3
        }

        candidates.append(resume_candidate)


    results = []
    

    for candidate in candidates:

        match_score = calculate_match_score(jd, candidate)
        explanation = explain_match(jd, candidate)
        interest = get_interest_score(candidate)

        final_score = (match_score * 0.7) + (interest["interest_score"] * 0.3)

        results.append({
            "Candidate": candidate["name"],
            "Final Score": round(final_score, 2),
            "Match Score": match_score,
            "Interest": interest["interest_level"],
            "Matched Skills": ", ".join(explanation["matched_skills"])
        })

    results = sorted(results, key=lambda x: x["Final Score"], reverse=True)

    st.subheader("🏆 Ranked Candidates")

    st.dataframe(pd.DataFrame(results), use_container_width=True)

    # 👉 ADD CHART HERE
    names = [r["Candidate"] for r in results]
    scores = [r["Final Score"] for r in results]

    fig, ax = plt.subplots()
    ax.barh(names, scores, color="skyblue")
    ax.set_xlabel("Score")
    ax.set_title("Candidate Ranking")

    st.pyplot(fig)
    