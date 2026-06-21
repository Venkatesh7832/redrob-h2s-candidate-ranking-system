SKILL_ALIASES = {

    "retrieval": [
        "information retrieval",
        "semantic retrieval",
        "vector retrieval"
    ],

    "vector database": [
        "pinecone",
        "faiss",
        "qdrant",
        "weaviate",
        "milvus"
    ],

    "embeddings": [
        "sentence transformers",
        "embedding models"
    ]
}

# src/feature_engineering.py

from datetime import datetime

# Skill match calculation based on required skills and candidate skills
def calculate_skill_match(
    candidate_skills,
    required_skills
):

    candidate_skills = [
        s.lower()
        for s in candidate_skills
    ]

    required_skills = [
        s.lower()
        for s in required_skills
    ]

    matched = 0

    for required in required_skills:

        for candidate in candidate_skills:

            if (
                required in candidate
                or
                candidate in required
            ):
                matched += 1
                break

    if len(required_skills) == 0:
        return 0

    return matched / len(required_skills)

# Experience score calculation based on years of experience
def calculate_experience_score(
    years
):

    if years < 2:
        return 0.2

    elif years < 4:
        return 0.5

    elif years <= 9:
        return 1.0

    elif years <= 12:
        return 0.8

    return 0.6

#Recruiter score calculation based on recruiter signals like response rate, saved by recruiters, and search appearances
def calculate_recruiter_score(
    signals
):

    response = signals.get(
        "recruiter_response_rate",
        0
    )

    saved = signals.get(
        "saved_by_recruiters_30d",
        0
    )

    search = signals.get(
        "search_appearance_30d",
        0
    )

    score = (
        response * 0.5 +
        min(saved/20,1)*0.25 +
        min(search/50,1)*0.25
    )

    return score

#Profile quality calculation based on profile completeness and GitHub activity score
def calculate_profile_quality(
    signals
):

    completeness = (
        signals.get(
            "profile_completeness_score",
            0
        ) / 100
    )

    github = max(
        signals.get(
            "github_activity_score",
            0
        ),
        0
    ) / 100

    return (
        completeness*0.6 +
        github*0.4
    )
    
# Availability score calculation based on open to work flag, notice period, and willingness to relocate
def calculate_availability_score(
    signals
):

    score = 0

    if signals.get(
        "open_to_work_flag",
        False
    ):
        score += 0.5

    notice = signals.get(
        "notice_period_days",
        90
    )

    if notice <= 30:
        score += 0.3

    if signals.get(
        "willing_to_relocate",
        False
    ):
        score += 0.2

    return score

# Honeypot detection based on signup and last active dates
def detect_honeypot(
    candidate
):

    penalty = 0

    signals = candidate[
        "redrob_signals"
    ]

    try:

        signup = datetime.strptime(
            signals["signup_date"],
            "%Y-%m-%d"
        )

        last_active = datetime.strptime(
            signals["last_active_date"],
            "%Y-%m-%d"
        )

        if last_active < signup:
            penalty += 0.3

    except:
        pass

    return penalty

# Final score calculation based on weighted scores and penalties
def calculate_final_score(
    skill_score,
    exp_score,
    recruiter_score,
    quality_score,
    availability_score,
    penalty
):

    final = (

        0.30 * skill_score +

        0.25 * exp_score +

        0.15 * recruiter_score +

        0.15 * quality_score +

        0.15 * availability_score

    )

    final -= penalty

    return round(final,4)

# Career relevance calculation based on job titles and descriptions in career history
def calculate_career_relevance(
    candidate
):

    keywords = [
        "retrieval",
        "ranking",
        "search",
        "recommendation",
        "vector",
        "embedding",
        "relevance",
        "matching",
        "semantic search",
        "information retrieval"
    ]

    score = 0

    career_history = candidate.get(
        "career_history",
        []
    )

    for job in career_history:

        text = (
            job.get("title", "")
            + " "
            + job.get(
                "description",
                ""
            )
        ).lower()

        for keyword in keywords:

            if keyword in text:
                score += 1

    return min(score / 10, 1.0)


if __name__ == "__main__":

    print(
        calculate_skill_match(
            ["python","ranking"],
            ["python","ranking","retrieval"]
        )
    )