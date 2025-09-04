import streamlit as st
import pandas as pd
from resume_screening import extract_text_from_pdf, rank_resumes

st.title("📄 AI-Powered Resume Screening Tool")

job_desc = st.text_area("Paste the Job Description here")

uploaded_files = st.file_uploader(
    "Upload multiple resumes (PDF)", type="pdf", accept_multiple_files=True
)

if st.button("Rank Candidates"):
    if not job_desc:
        st.warning("Please paste a job description.")
    elif not uploaded_files:
        st.warning("Please upload at least one resume.")
    else:
        resumes_texts = [extract_text_from_pdf(f) for f in uploaded_files]
        file_names = [f.name for f in uploaded_files]
        results = rank_resumes(job_desc, resumes_texts, file_names)
        df_results = pd.DataFrame(results, columns=["Resume", "Score"])
        st.dataframe(df_results)
        csv = df_results.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Results as CSV",
            csv,
            "ranked_resumes.csv",
            "text/csv"
        )
