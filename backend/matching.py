from backend.jd_parser import parse_jd

def calculate_match_score(jd, candidate):
    jd_data = parse_jd(jd)

    jd_skills = set(jd_data["skills"])
    cand_skills = set(candidate["skills"].split(","))

    # Skill overlap score
    if len(jd_skills) == 0:
        skill_score = 0
    else:
        skill_score = len(jd_skills & cand_skills) / len(jd_skills)

    # Experience score
    jd_exp = jd_data["experience"]
    cand_exp = int(candidate["experience"])

    if cand_exp >= jd_exp:
        exp_score = 1
    else:
        exp_score = cand_exp / jd_exp if jd_exp > 0 else 0

    # Final weighted score
    final_score = (skill_score * 0.7) + (exp_score * 0.3)

    return round(final_score, 2)


def explain_match(jd, candidate):
    jd_data = parse_jd(jd)

    jd_skills = set(jd_data["skills"])
    cand_skills = set(candidate["skills"].split(","))

    matched = jd_skills & cand_skills
    missing = jd_skills - cand_skills

    return {
        "matched_skills": list(matched),
        "missing_skills": list(missing)
    }