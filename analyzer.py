import fitz
import re
from skill_db import skills_list
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def extract_pdf_text(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text.lower()

def extract_skills(text):
    found = []
    for skill in skills_list:
        if skill.lower() in text:
            found.append(skill)
    return list(set(found))

def match_score(resume, jd):
    texts = [resume, jd]
    tfidf = TfidfVectorizer()
    matrix = tfidf.fit_transform(texts)
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(score * 100, 2)

def missing_skills(resume_skills, jd_skills):
    return list(set(jd_skills) - set(resume_skills))

def ats_score(resume_text, jd_text):
    jd_words = jd_text.split()
    count = 0
    for word in jd_words:
        if word in resume_text:
            count += 1
    return round((count / len(jd_words)) * 100, 2)