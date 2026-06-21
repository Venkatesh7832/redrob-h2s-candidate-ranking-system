#import necessary modules and functions

from candidate_parser import (
    load_candidates,
    get_candidate_skills,
    get_candidate_experience
)

from feature_engineering import (
    calculate_skill_match,
    calculate_experience_score,
    calculate_recruiter_score,
    calculate_profile_quality,
    calculate_availability_score,
    detect_honeypot,
    calculate_final_score,
    calculate_career_relevance
)

from retrieval_engine import (
    build_candidate_document,
    calculate_tfidf_similarity
)

from explainability import generate_reason
        
# Ranking function that takes candidates and required skills, and returns ranked candidates based on calculated scores
def rank_candidates(
    candidates,
    required_skills,
    jd_text = """python retrieval ranking embeddings"""
):

    ranked = []

    for candidate in candidates:
        candidate_doc = (
        build_candidate_document(
        candidate
            )
        )

        retrieval_score = (
        calculate_tfidf_similarity(
            jd_text,
            candidate_doc
            )
        )
        
        skills = get_candidate_skills(
            candidate
        )

        experience = (
            get_candidate_experience(
                candidate
            )
        )

        signals = candidate[
            "redrob_signals"
        ]
        
        skill_score = (
            calculate_skill_match(
                skills,
                required_skills
            )
        )

        exp_score = (
            calculate_experience_score(
                experience
            )
        )

        recruiter_score = (
            calculate_recruiter_score(
                signals
            )
        )

        quality_score = (
            calculate_profile_quality(
                signals
            )
        )

        availability_score = (
            calculate_availability_score(
                signals
            )
        )

        penalty = detect_honeypot(
            candidate
        )
        
        career_score = (
            calculate_career_relevance(
                candidate
            )
        )
        
        
        if skill_score < 0.10:
            penalty += 0.35
        
        final_score = (
            0.25 * skill_score +
            0.20 * exp_score +
            0.15 * retrieval_score +
            0.15 * career_score +
            0.10 * recruiter_score +
            0.10 * quality_score +
            0.05 * availability_score
        ) - penalty  
    
        if skill_score == 0:
            continue

        if final_score <= 0:
            continue
             
        reason = generate_reason(
            candidate,
            skill_score,
            exp_score,
            recruiter_score,
            retrieval_score,
            career_score
        )
        
        for idx, candidate in enumerate(ranked, start=1):
            candidate["rank"] = idx
            
        ranked.append({

            "candidate_id":
            candidate["candidate_id"],

            "score":
            round(float(final_score),4),

            "skill_score":
            round(float(skill_score),4),

            "experience_score":
            round(float(exp_score),4),
            
            "career_score":
            round(float(career_score),4),
            
            "reason": 
            reason
        })
        
    ranked = sorted(
        ranked,
        key=lambda x: x["score"],
        reverse=True
    )
    
    
    
    return ranked

#
if __name__ == "__main__":

    from candidate_parser import (
        load_candidates
    )

    candidates = load_candidates(
        "data/sample_candidates.json"
    )

    required_skills = [
        "python",
        "retrieval",
        "ranking",
        "embeddings"
    ]

    ranked = rank_candidates(
        candidates,
        required_skills,
        jd_text="""python retrieval ranking embeddings"""
    )

