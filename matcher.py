
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    score = round(similarity[0][0] * 100, 2)

    return score


def analyze_skills(resume_text, job_description):

    skills = [
        "Python",
        "SQL",
        "Java",
        "Machine Learning",
        "Deep Learning",
        "Pandas",
        "NumPy",
        "HTML",
        "CSS",
        "Flask",
        "Streamlit",
        "Excel",
        "Power BI",
        "Data Analysis"
    ]

    resume_lower = resume_text.lower()
    job_lower = job_description.lower()

    matched_skills = []
    missing_skills = []

    for skill in skills:

        if skill.lower() in job_lower:

            if skill.lower() in resume_lower:
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

    return matched_skills, missing_skills
