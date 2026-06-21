# src/candidate_parser.py

import json


def load_candidates(filepath):

    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def get_candidate_skills(candidate):

    skills = []

    for skill in candidate.get("skills", []):
        skills.append(skill["name"].lower())

    return skills


def get_candidate_summary(candidate):

    profile = candidate.get("profile", {})

    return profile.get("summary", "")


def get_candidate_experience(candidate):

    return candidate["profile"].get(
        "years_of_experience", 0
    )


if __name__ == "__main__":

    candidates = load_candidates(
        "data/sample_candidates.json"
    )

    print("Total Candidates:", len(candidates))

    first = candidates[0]

    print(first["candidate_id"])

    print(get_candidate_skills(first))
