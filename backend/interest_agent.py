import random

def simulate_candidate_response(candidate):
    # simple simulation based on experience (for demo realism)
    if candidate["experience"] >= 5:
        return "Very interested in senior backend roles, especially AWS and scalable systems."
    elif candidate["experience"] >= 3:
        return "Open to opportunities, especially backend development roles."
    else:
        return "Exploring opportunities but still learning."


def evaluate_interest(response):
    response = response.lower()

    if "very interested" in response or "excited" in response:
        return "High"
    elif "open" in response:
        return "Medium"
    else:
        return "Low"


def get_interest_score(candidate):
    response = simulate_candidate_response(candidate)
    level = evaluate_interest(response)

    score_map = {
        "High": 1.0,
        "Medium": 0.6,
        "Low": 0.3
    }

    return {
        "response": response,
        "interest_level": level,
        "interest_score": score_map[level]
    }