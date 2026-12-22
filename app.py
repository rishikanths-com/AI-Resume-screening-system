
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from resume_parser import (
    extract_text_from_pdf,
    extract_email,
    extract_phone,
    extract_name
)

from matcher import (
    calculate_match_score,
    analyze_skills
)


st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening System")


st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

h1 {
    color: #17365D;
    text-align: center;
}

.stButton button {
    background-color: #17365D;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h3 style='text-align:center;color:#4169E1;'>"
    "Smart Recruitment & Candidate Analysis"
    "</h3>",
    unsafe_allow_html=True
)

st.write(
    "Upload candidate resumes and evaluate their "
    "skills against job requirements."
)


st.divider()

# Resume Upload
st.subheader("1. Upload Candidate Resume")

uploaded_file = st.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)

# Job Description
st.subheader("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200
)

# Analyze Button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload a PDF resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        try:
            resume_text = extract_text_from_pdf(
                uploaded_file
            )

            if not resume_text.strip():
                st.error(
                    "No readable text found in this PDF."
                )
                st.stop()

            email = extract_email(resume_text)
            phone = extract_phone(resume_text)
            name = extract_name(resume_text)

            score = calculate_match_score(
                resume_text,
                job_description
            )

            matched, missing = analyze_skills(
                resume_text,
                job_description
            )

            st.divider()

            st.header("3. Screening Results")
            st.markdown("### Candidate Screening Summary")

            st.info(
               "This report provides an estimated resume match "
               "based on skills and text similarity."
)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Resume Match Score",
                f"{score}%"
            )
            st.subheader("ATS Match Analysis")

            st.progress(float(score) / 100)

            st.write(f"Resume Match Score: {score}%")

            col2.metric(
                "Matched Skills",
                len(matched)
            )

            col3.metric(
                "Missing Skills",
                len(missing)
            )

            st.subheader("Candidate Information")

            st.write("Name:", name)
            st.write("Email:", email)
            st.write("Phone:", phone)

            
            st.subheader("Skills Analysis")

            col1, col2 = st.columns(2)

            with col1:
             st.markdown("### Matched Skills")

             if matched:
                for skill in matched:
                  st.success("✓ " + skill)
             else:
                st.info("No matched skills found.")

            with col2:
             st.markdown("### Missing Skills")

            if missing:
               for skill in missing:
                  st.warning("✗ " + skill)
            else:
             st.success("No missing skills found.")

            st.subheader("Skills Analysis Chart")

            chart_data = pd.DataFrame({
                "Category": [
                    "Matched Skills",
                    "Missing Skills"
                ],
                "Count": [
                    len(matched),
                    len(missing)
                ]
            })
            st.divider()

            st.subheader("Screening Status")

            if score >= 75:   
             st.success("High Resume Match")

            elif score >= 50:
             st.warning("Moderate Resume Match")

            else:
              st.error("Low Resume Match")

            fig, ax = plt.subplots()

            ax.bar(
                chart_data["Category"],
                chart_data["Count"]
            )

            ax.set_ylabel("Number of Skills")
            ax.set_title("Resume Skills Analysis")

            st.pyplot(fig)
            plt.close(fig)

        except Exception as e:
            st.error(f"Error analyzing resume: {e}")
