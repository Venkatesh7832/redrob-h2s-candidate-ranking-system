# Redbro-AI: Intelligent Candidate Ranking System

## Problem Statement

Traditional candidate matching systems rely heavily on keyword matching and often fail to identify the most relevant candidates. Our goal is to build an explainable AI-powered candidate ranking system that evaluates candidate relevance holistically.

## Solution Overview

Our Hybrid Candidate Intelligence Engine combines:

* Job Description Understanding
* Skill Matching
* Career History Analysis
* Recruiter Signals
* Profile Quality Assessment
* Explainable Ranking

## Architecture

JD Input
→ JD Parser
→ Feature Engineering
→ Retrieval Engine
→ Ranking Engine
→ Explainability Layer
→ Ranked Candidate Output

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* TF-IDF Retrieval
* JSON
* GitHub

## Results

* Candidates Evaluated: 50
* Candidates Shortlisted: 6
* Filtering Efficiency: 88%
* Explainability Generated: 100% of shortlisted candidates

## How to Run

```bash
python src/main.py
```

## Output

The system generates:

```text
outputs/ranked_candidates.csv
```

containing ranked candidate recommendations and explanations.


## Sample Output

Total Candidates Evaluated: 50

Candidates Shortlisted: 6

Top Ranked Candidates:

| Rank | Candidate ID | Score  |
| ---- | ------------ | ------ |
| 1    | CAND_0000031 | 0.5944 |
| 2    | CAND_0000001 | 0.4133 |
| 3    | CAND_0000032 | 0.3437 |
| 4    | CAND_0000043 | 0.3230 |

Example Explanation:

Candidate CAND_0000031 was ranked first due to:

• Vector database expertise (FAISS, Pinecone)
• Experience with embeddings
• Strong retrieval expertise
• Relevant career history
• High recruiter engagement
