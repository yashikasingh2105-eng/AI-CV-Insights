
import streamlit as st

st.set_page_config(
    page_title="ResumeIQ",
    page_icon="📄",
    layout="wide"
)

st.title("🚀 ResumeIQ")
st.subheader("AI-Powered Resume Analyzer")

st.write(
    "Upload your resume and compare it with "
    "a job description to identify skill gaps."
)

st.divider()

resume = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste the Job Description",
    placeholder="Paste the job requirements here..."
)

if st.button("Analyze Resume"):
    if resume is not None and job_description.strip():
        st.success("Your resume is ready for analysis!")
    else:
        st.warning("Please upload a resume and enter a job description.")
