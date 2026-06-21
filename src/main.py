#import necessary libraries
import pandas as pd

from jd_parser import (
    extract_jd_text,
    extract_required_skills
)

from candidate_parser import (
    load_candidates
)

from ranking_engine import (
    rank_candidates
)

# Read JD and extract required skills
jd = extract_jd_text(
    "data/job_description.docx"
)

required_skills = (
    extract_required_skills(jd)
)

# Read candidates from JSON file
candidates = load_candidates(
    "data/sample_candidates.json"
)

# Rank candidates based on required skills
ranked = rank_candidates(
    candidates,
    required_skills,
    jd
)

top_100 = ranked[:100]

# Save CSV of top 100 candidates with their scores and relevant information for recruiter review
df = pd.DataFrame(
    top_100
)

df.to_csv(
    "outputs/ranked_candidates.csv",
    index=False
)

print(f"Total candidates: {len(candidates)}")
print(f"Top candidates generated: {len(top_100)}")
print("CSV saved to outputs/ranked_candidates.csv")
