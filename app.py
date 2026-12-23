
import streamlit as st
import pandas as pd
from pypdf import PdfReader

st.set_page_config(
    page_title="ResumeIQ",
    page_icon="📄",
    layout="wide"
)

st.title("🚀 ResumeIQ")
st.subheader("AI-Powered Resume Analyzer")
st.write("Analyze your resume against a job description.")

st.divider()

resume = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste the Job Description",
    height=180,
    placeholder="Paste the job requirements here..."
)

skills = [
    "python", "java", "c++", "sql",
    "html", "css", "javascript",
    "react", "machine learning",
    "artificial intelligence", "deep learning",
    "data analysis", "pandas", "numpy",
    "git", "github", "communication",
    "problem solving", "docker", "aws"
]

if st.button("Analyze Resume", type="primary"):

    if resume is None or not job_description.strip():
        st.warning("Please upload a resume and enter a job description.")

    else:
        try:
            reader = PdfReader(resume)
            resume_text = " ".join(
                page.extract_text() or ""
                for page in reader.pages
            ).lower()

            job_text = job_description.lower()

            matched = [
                skill for skill in skills
                if skill in resume_text and skill in job_text
            ]

            missing = [
                skill for skill in skills
                if skill in job_text and skill not in resume_text
            ]

            required = [
                skill for skill in skills
                if skill in job_text
            ]

            score = (
                len(matched) / len(required) * 100
                if required else 0
            )

            st.divider()
            st.header("📊 Analysis Results")

            col1, col2, col3 = st.columns(3)

            col1.metric("Match Score", f"{score:.1f}%")
            col2.metric("Matched Skills", len(matched))
            col3.metric("Missing Skills", len(missing))

            st.progress(int(score))

            st.subheader("✅ Matching Skills")
            if matched:
                st.write(", ".join(matched))
            else:
                st.info("No matching skills found.")

            st.subheader("📌 Skills to Improve")
            if missing:
                st.write(", ".join(missing))
            else:
                st.success("No missing listed skills!")

            results = pd.DataFrame({
                "Matched Skills": pd.Series(matched),
                "Missing Skills": pd.Series(missing)
            })

            st.download_button(
                "Download Analysis",
                results.to_csv(index=False),
                file_name="resume_analysis.csv",
                mime="text/csv"
            )

            st.caption(
                "This is a basic keyword-based analysis, "
                "not an AI assessment. The score only measures "
                "matches among the listed skills."
            )

        except Exception as e:
            st.error(f"Unable to read the PDF: {e}")
