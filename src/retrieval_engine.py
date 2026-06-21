# Retrieval Engine for Job Description and Candidate Matching
# import necessary libraries
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Function to build a candidate document from their profile, skills, and career history
def build_candidate_document(candidate):

    text_parts = []

    profile = candidate.get("profile", {})

    text_parts.append(
        profile.get("summary", "")
    )

    for skill in candidate.get("skills", []):
        text_parts.append(
            skill.get("name", "")
        )

    for job in candidate.get(
        "career_history",
        []
    ):

        text_parts.append(
            job.get("title", "")
        )

        text_parts.append(
            job.get(
                "description",
                ""
            )
        )

    return " ".join(text_parts)

#Build JD document from job description text
def build_jd_document(jd_text):
    return jd_text

# Calculate similarity 
def calculate_tfidf_similarity(
    jd_text,
    candidate_text
):

    docs = [
        jd_text,
        candidate_text
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = (
        vectorizer.fit_transform(
            docs
        )
    )

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return similarity

# Quick Test
if __name__ == "__main__":

    jd = """Python Retrieval Ranking"""

    candidate = """Python Retrieval"""

    score = (
        calculate_tfidf_similarity(
            jd,
            candidate
        )
    )

    print(score)
