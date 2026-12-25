"""Transparent baseline skill taxonomy and extraction helpers."""
SKILLS = {
    "Python":["python"], "Java":["java"], "C++":["c++"], "SQL":["sql","mysql","postgresql"],
    "Machine Learning":["machine learning","scikit-learn","sklearn"],
    "Deep Learning":["deep learning","tensorflow","pytorch","keras"],
    "NLP":["nlp","natural language processing","spacy","nltk"],
    "Data Analysis":["data analysis","pandas","numpy","excel"],
    "AWS":["aws","amazon web services","ec2","s3","lambda"],
    "Azure":["azure"], "Docker":["docker"], "Kubernetes":["kubernetes","k8s"],
    "Git":["git","github"], "FastAPI":["fastapi"], "Flask":["flask"], "Django":["django"],
    "Streamlit":["streamlit"], "LangChain":["langchain"], "REST API":["rest api","restful api"],
    "Communication":["communication","stakeholder communication"],
    "Project Management":["project management","agile","scrum"],
    "Linux":["linux","ubuntu"], "Networking":["networking","tcp/ip","dns"],
}

def extract_skills(text: str) -> list[str]:
    lower=text.lower()
    found=[]
    for skill, aliases in SKILLS.items():
        if any(alias in lower for alias in aliases):
            found.append(skill)
    return sorted(found)

def skill_gap(resume_skills: list[str], job_skills: list[str]) -> list[str]:
    have={s.lower() for s in resume_skills}
    return [s for s in job_skills if s.lower() not in have]
