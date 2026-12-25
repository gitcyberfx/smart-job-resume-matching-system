"""Semantic matcher with a lightweight TF-IDF fallback."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def similarity_score(resume_text: str, job_text: str) -> tuple[float,str]:
    if not resume_text.strip() or not job_text.strip():
        return 0.0,"empty"
    try:
        from sentence_transformers import SentenceTransformer
        model=SentenceTransformer("all-MiniLM-L6-v2")
        vectors=model.encode([resume_text,job_text],normalize_embeddings=True)
        score=float(vectors[0] @ vectors[1])
        return round(max(0.0,min(1.0,score))*100,2),"sentence-transformers"
    except Exception:
        matrix=TfidfVectorizer(ngram_range=(1,2),stop_words="english").fit_transform([resume_text,job_text])
        score=float(cosine_similarity(matrix[0:1],matrix[1:2])[0][0])
        return round(score*100,2),"tfidf-fallback"

def recommendations(missing: list[str]) -> list[str]:
    if not missing:
        return ["Your detected skills cover the skills identified in this job description. Tailor your experience bullets to show measurable impact."]
    return [f"If you genuinely have experience with {skill}, add a specific project or achievement demonstrating it." for skill in missing]
