# src/jd_parser.py

from docx import Document
import re


def extract_jd_text(filepath):
    doc = Document(filepath)

    text = []

    for para in doc.paragraphs:
        text.append(para.text)

    return "\n".join(text)


def extract_required_skills(jd_text):

    important_skills = {
        "python": 10,
        "retrieval": 10,
        "ranking": 10,
        "embeddings": 10,
        "vector database": 9,
        "milvus": 9,
        "faiss": 9,
        "qdrant": 9,
        "weaviate": 9,
        "pinecone": 9,
        "llm": 8,
        "fine-tuning": 8,
        "lora": 8,
        "qlora": 8,
        "evaluation": 7,
        "ndcg": 7,
        "mrr": 7,
        "map": 7
    }

    found = []

    lower_text = jd_text.lower()

    for skill in important_skills:
        if skill.lower() in lower_text:
            found.append(skill)

    return found


if __name__ == "__main__":

    jd = extract_jd_text("data/job_description.docx")

    skills = extract_required_skills(jd)

    print("\nRequired Skills:\n")

    for s in skills:
        print("-", s)