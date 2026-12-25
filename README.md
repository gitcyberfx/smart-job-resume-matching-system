# Smart Job & Resume Matching System

A resume-analysis and job-matching prototype built with Python, NLP, Streamlit, Pandas and Sentence Transformers. It extracts text from PDF/DOCX resumes, identifies skills, compares a resume with a job description, highlights missing skills and suggests improvements.

## Features
- Upload PDF or DOCX resumes, or paste resume text
- Paste a job description
- Extract skills using a transparent configurable skills dictionary
- Semantic similarity using a pretrained Sentence Transformers model
- TF-IDF fallback when the embedding model is unavailable
- Missing-skill analysis and actionable suggestions
- Streamlit user interface

## Run locally
Python 3.10 or 3.11 recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

On first run, Sentence Transformers downloads the pretrained `all-MiniLM-L6-v2` model. If unavailable, the app falls back to TF-IDF.

## Evaluation
```bash
pytest -q
```
The tests verify text extraction helpers, skill identification, missing-skill logic and scoring behaviour. They are software tests, not a claim of real-world hiring accuracy. No supervised model is trained in this prototype: it uses a pretrained sentence-embedding model and similarity scoring. A future evaluation should use a labelled resume/job dataset and report ranking metrics such as Precision@K and nDCG.

## Limitations
- Skill extraction uses a curated keyword dictionary; it may miss synonyms and context.
- Similarity is an estimate, not a hiring decision or guarantee of job fit.
- Do not upload sensitive personal information to an untrusted deployment.
- Resume parsing quality depends on PDF/DOCX text being selectable; scanned PDFs need OCR, which is not included.
