import pandas as pd
from matching import calculate_match_score, explain_match
from interest_agent import get_interest_score

jd = """
Looking for Backend Engineer with Python, Django, AWS and 3+ years experience
"""

df = pd.read_csv("data/candidates.csv")

results = []

for _, row in df.iterrows():
    candidate_dict = row.to_dict()

    match_score = calculate_match_score(jd, candidate_dict)
    explanation = explain_match(jd, candidate_dict)

    interest = get_interest_score(candidate_dict)

    final_score = (match_score * 0.7) + (interest["interest_score"] * 0.3)

    results.append({
        "name": row["name"],
        "match_score": match_score,
        "interest_level": interest["interest_level"],
        "final_score": round(final_score, 2),
        "explanation": explanation
    })

results = sorted(results, key=lambda x: x["final_score"], reverse=True)

import json

print("\n======= AI TALENT SHORTLIST =======\n")

for r in results:
    output = {
        "candidate": r["name"],
        "final_score": r["final_score"],
        "match_score": r["match_score"],
        "interest_level": r["interest_level"],
        "matched_skills": r["explanation"]["matched_skills"],
        "missing_skills": r["explanation"]["missing_skills"]
    }

    print(json.dumps(output, indent=2))
    print("\n-----------------------------------\n")