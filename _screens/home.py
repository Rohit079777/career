import streamlit as st
from utils.navigation import go_to


def show():
    with open("assets/css/home.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    if st.session_state.get("do_logout"):
        st.session_state.clear()
        st.session_state.page = "login"
        st.rerun()

    st.markdown("""
        <div class="top-nav">
            <div class="nav-brand">CareerPath AI <span class="pulse-dot"></span></div>
            <form class="logout-wrap" action="" method="get">
                <button class="logout-html" type="submit" name="logout" value="1">Logout</button>
            </form>
        </div>
    """, unsafe_allow_html=True)

    if st.query_params.get("logout") == "1":
        st.session_state.clear()
        st.session_state.page = "login"
        st.query_params.clear()
        st.rerun()

    st.markdown('<div class="page-shell">', unsafe_allow_html=True)

    st.markdown("""
    <div class="hero-panel">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Smart Guidance Hub</div>
                <h1 class="hero-title">CareerPath AI</h1>
                <p class="hero-sub">
                    Explore career recommendations and analyze resumes from one calm, guided workspace built to help you make better next-step decisions.
                </p>
            </div>
            <div class="hero-insights">
                <div class="mini-card">
                    <div class="mini-icon">\U0001f680</div>
                    <div class="mini-title">Career Recommendation</div>
                    <div class="mini-text">Discover strong-fit paths from your skills with a simple AI-guided flow.</div>
                </div>
                <div class="mini-card">
                    <div class="mini-icon">\U0001f4c4</div>
                    <div class="mini-title">Resume Analyzer</div>
                    <div class="mini-text">Review resume strength and spot improvement areas with a cleaner workflow.</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-label">Choose Your Workspace</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="action-card career-card">
            <div class="action-head">
                <div class="action-icon">\U0001f680</div>
                <div class="action-pill">Guided Path</div>
            </div>
            <div class="action-title">Career Recommendation</div>
            <div class="action-desc">
                Match your skills with suitable roles and get a clearer direction for your next academic or professional move.
            </div>
            <div class="action-meta">
                <span class="action-dot"></span>
                Skill-based career suggestions in one flow
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Career Recommendation", use_container_width=True):
            st.session_state.page = "career_input"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="action-card resume-card">
            <div class="action-head">
                <div class="action-icon">\U0001f4c4</div>
                <div class="action-pill">Document Review</div>
            </div>
            <div class="action-title">Resume Analyzer</div>
            <div class="action-desc">
                Upload your resume for a focused review experience that helps you refine presentation and readiness.
            </div>
            <div class="action-meta">
                <span class="action-dot"></span>
                Fast resume insight with a cleaner interface
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Resume Analyzer", use_container_width=True):
            st.session_state.page = "resume_upload"
            st.rerun()

    st.markdown("""
    <div class="page-footer">
        CareerPath AI &nbsp;\u2022&nbsp; Student Guidance Workspace
    </div>
    </div>
    """, unsafe_allow_html=True)
