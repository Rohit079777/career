import streamlit as st
from utils.navigation import go_back
from backend.resume_logic import analyze_resume
from utils.navigation import go_to


def show():
    with open("assets/css/resume_upload.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # Back button
    st.button("\u2190 Back", on_click=go_back)

    # Title and subtitle
    st.markdown("""
        <div class="ra-title-row">
            <span class="ra-title-icon">\U0001f4c4</span>
            <h1 class="ra-title-text">Resume Analyzer</h1>
        </div>
        <p class="ra-subtitle">Upload your resume and paste a job description to analyze ATS match.</p>
    """, unsafe_allow_html=True)

    # Upload resume
    st.markdown("""
        <div class="ra-label">
            <span class="ra-label-bar"></span>
            Upload Resume (PDF)
        </div>
    """, unsafe_allow_html=True)
    resume = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"],
        label_visibility="collapsed",
        key="resume_upload",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Job description
    st.markdown("""
        <div class="ra-label">
            <span style="font-size:1rem;">\U0001f4cb</span>
            Paste Job Description
        </div>
    """, unsafe_allow_html=True)
    jd = st.text_area(
        "Job Description",
        height=200,
        placeholder="Paste the job description here...",
        label_visibility="collapsed",
        key="job_desc",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Analyze button
    if st.button("\U0001f50d Analyze Resume"):
        if not resume or not jd.strip():
            st.warning("\u26a0\ufe0f Please upload resume and paste job description.")
        else:
            with st.spinner("\U0001f916 AI analyzing your resume... Please wait (10-20 sec)"):
                result = analyze_resume(resume, jd)
            st.session_state.resume_result = result
            go_to("resume_result")
