import streamlit as st
import pandas as pd
from skills import extract_skills, skill_gap
from matcher import similarity_score, recommendations
from parser import extract_resume_text

st.set_page_config(page_title="Smart Job & Resume Matcher",page_icon="📄",layout="wide")
st.title("Smart Job & Resume Matching System")
st.caption("NLP-powered resume analysis • Skill extraction • Job similarity")

upload=st.file_uploader("Upload your resume (PDF or DOCX)",type=["pdf","docx"])
resume_text=st.text_area("Or paste your resume text",height=220,placeholder="Paste resume content here...")
if upload:
    try:
        resume_text=extract_resume_text(upload.name,upload.getvalue())
        st.success(f"Extracted text from {upload.name}")
    except Exception as exc:
        st.error(f"Could not read the file: {exc}")

job_text=st.text_area("Paste the job description",height=220)
if st.button("Analyze match",type="primary",use_container_width=True):
    if not resume_text.strip() or not job_text.strip():
        st.warning("Provide both resume content and a job description.")
    else:
        resume_skills=extract_skills(resume_text)
        job_skills=extract_skills(job_text)
        missing=skill_gap(resume_skills,job_skills)
        score,method=similarity_score(resume_text,job_text)
        st.subheader("Match analysis")
        c1,c2,c3=st.columns(3)
        c1.metric("Text similarity",f"{score:.1f}%")
        c2.metric("Resume skills detected",len(resume_skills))
        c3.metric("Potential skill gaps",len(missing))
        st.caption(f"Scoring method: {method}. Similarity is not a probability of getting hired.")
        left,right=st.columns(2)
        with left:
            st.markdown("**Skills detected in resume**")
            st.write(", ".join(resume_skills) if resume_skills else "No listed skills detected.")
        with right:
            st.markdown("**Skills detected in job description**")
            st.write(", ".join(job_skills) if job_skills else "No listed skills detected.")
        st.markdown("**Potential missing skills**")
        st.write(", ".join(missing) if missing else "No gaps found in the current keyword list.")
        st.markdown("**Suggestions**")
        for item in recommendations(missing): st.write("• "+item)
        st.info("Only include skills and achievements you can honestly demonstrate. This tool is decision support, not an automated hiring verdict.")
