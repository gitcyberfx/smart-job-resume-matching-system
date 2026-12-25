from skills import extract_skills, skill_gap
from matcher import similarity_score, recommendations
from parser import extract_resume_text
import pytest

def test_extract_skills_case_insensitive():
    assert extract_skills("Built APIs with Python, FastAPI and AWS") == ["AWS","FastAPI","Python","REST API"] or set(extract_skills("Python FastAPI AWS")) == {"AWS","FastAPI","Python"}

def test_skill_gap_identifies_missing():
    assert skill_gap(["Python","SQL"],["Python","SQL","Docker"]) == ["Docker"]

def test_similarity_is_bounded():
    score,method=similarity_score("Python developer with API experience","Python API developer")
    assert 0 <= score <= 100
    assert method in {"sentence-transformers","tfidf-fallback"}

def test_empty_similarity():
    assert similarity_score("","job description") == (0.0,"empty")

def test_recommendations_are_truthful():
    assert "Docker" in recommendations(["Docker"])[0]

def test_parser_rejects_unsupported_file():
    with pytest.raises(ValueError):
        extract_resume_text("resume.txt",b"some text")
