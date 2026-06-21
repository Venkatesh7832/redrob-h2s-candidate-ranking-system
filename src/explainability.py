# Explainability module to generate human-readable reasons for candidate suitability
from candidate_parser import get_candidate_skills

# Generate human-readable reasons for candidate suitability

def generate_reason(
    candidate,
    skill_score,
    exp_score,
    recruiter_score,
    retrieval_score,
    career_score
):

    reasons = []

    skills = [

        skill["name"].lower()

        for skill in candidate.get(
            "skills",
            []
        )

        if "name" in skill
    ]
    

    vector_db_skills = [
        "faiss",
        "pinecone",
        "qdrant",
        "weaviate",
        "milvus"
    ]

    found_vector_db = [
        skill
        for skill in vector_db_skills
        if skill in skills
    ]

    if found_vector_db:

        reasons.append(
            f"Vector database expertise ({', '.join(found_vector_db)})"
        )

    if "embeddings" in skills:

        reasons.append(
            "Experience with embeddings"
        )

    if (
        "information retrieval" in skills
        or
        "retrieval" in skills
    ):

        reasons.append(
            "Strong retrieval expertise"
        )

    if career_score >= 0.5:

        reasons.append(
            "Relevant career history"
        )

    if exp_score >= 0.8:

        reasons.append(
            "Relevant experience"
        )

    if recruiter_score >= 0.7:

        reasons.append(
            "High recruiter engagement"
        )

    if retrieval_score >= 0.6:

        reasons.append(
            "Strong JD similarity"
        )

    if not reasons:

        reasons.append(
            "General profile match"
        )

    return ", ".join(reasons)