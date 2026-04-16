from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import os

from analyzer import *

app = FastAPI()
templates = Jinja2Templates(directory="templates")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze", response_class=HTMLResponse)
async def analyze(
    request: Request,
    resume: UploadFile = File(...),
    jd: str = Form(...)
):
    file_path = f"{UPLOAD_FOLDER}/{resume.filename}"

    with open(file_path, "wb") as f:
        f.write(await resume.read())

    resume_text = extract_pdf_text(file_path)
    jd_text = jd.lower()

    resume_sk = extract_skills(resume_text)
    jd_sk = extract_skills(jd_text)

    score = match_score(resume_text, jd_text)
    ats = ats_score(resume_text, jd_text)
    miss = missing_skills(resume_sk, jd_sk)

    suggestions = []
    if miss:
        suggestions.append("Add missing skills in projects or experience section.")
    if ats < 70:
        suggestions.append("Use more keywords from job description.")
    if score < 60:
        suggestions.append("Tailor your resume for this job role.")

    return templates.TemplateResponse("index.html", {
        "request": request,
        "score": score,
        "ats": ats,
        "resume_skills": resume_sk,
        "missing": miss,
        "suggestions": suggestions
    })