import streamlit as st
from backend.admin_logic import get_dashboard_stats
from utils.navigation import go_to

def show():
    with open("assets/css/admin_dashboard.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # ---------- LOGOUT ----------
    if st.query_params.get("logout") == "1":
        st.session_state.clear()
        st.session_state.page = "login"
        st.query_params.clear()
        st.rerun()

    # ---------- NAV ----------
    st.markdown("""
    <div class="top-nav">
        <div class="nav-brand">
            🎓 CareerPath AI <span class="pulse-dot"></span>
        </div>
        <form action="" method="get" style="margin:0;">
            <button class="logout-btn" type="submit" name="logout" value="1">🚪 Logout</button>
        </form>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="page-body">', unsafe_allow_html=True)

    # ---------- HERO ----------
    st.markdown("""
    <div class="hero">
        <div class="hero-icon">🔐</div>
        <div>
            <span class="hero-heading">Admin Dashboard</span>
            <p class="hero-sub">Manage students, generate reports &amp; oversee your institution</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- SUCCESS ----------
    st.markdown("""
    <div class="success-banner">
        <div class="check-circle">✓</div>
        Admin login successful — you have full access.
    </div>
    """, unsafe_allow_html=True)

    # ---------- STATS ----------
    stats = get_dashboard_stats()
    st.markdown(f"""
    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-label">Total Students</div>
            <div class="stat-value">{stats["total_students"]}</div>
            <div class="stat-note">Registered student accounts</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Active Students</div>
            <div class="stat-value">{stats["active_students"]}</div>
            <div class="stat-note">Currently enabled accounts</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">RFID Assigned</div>
            <div class="stat-value">{stats["rfid_assigned"]}</div>
            <div class="stat-note">Cards linked for RFID login</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Disabled Students</div>
            <div class="stat-value">{stats["disabled_students"]}</div>
            <div class="stat-note">Accounts currently blocked</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- DECO STRIP ----------
    st.markdown("""
    <div class="deco-strip">
        <svg width="52" height="52" viewBox="0 0 52 52" fill="none" xmlns="http://www.w3.org/2000/svg">
          <rect width="52" height="52" rx="14" fill="#d4f5e4"/>
          <circle cx="26" cy="19" r="7" fill="#48bb78"/>
          <path d="M11 41c0-8.284 6.716-15 15-15s15 6.716 15 15" stroke="#48bb78" stroke-width="2.5" stroke-linecap="round"/>
          <circle cx="39" cy="15" r="4" fill="#9ae6b4"/>
          <circle cx="13" cy="15" r="4" fill="#9ae6b4"/>
        </svg>
        <div class="deco-text">
            <strong>Institution Overview</strong>
            Select a quick action below to manage student data or export PDF reports.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ---------- SECTION LABEL ----------
    st.markdown('<div class="section-label">⚡ Quick Actions</div>', unsafe_allow_html=True)

    # ---------- ACTION CARDS ----------
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="action-card students-card">
            <div class="action-head">
                <div class="action-icon">👨‍🎓</div>
                <div class="action-pill">Core Access</div>
            </div>
            <div class="action-title">Student Management</div>
            <div class="action-desc">
                Add, edit or remove student records with a cleaner admin workflow and quick profile review.
            </div>
            <div class="action-meta">
                <span class="action-dot"></span>
                Profiles, progress, and updates in one place
            </div>
            <div class="action-cta-note">Open the management workspace</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Student Management", key="btn_students", use_container_width=True):
            go_to("admin_students")

    with col2:
        st.markdown("""
        <div class="action-card pdf-card">
            <div class="action-head">
                <div class="action-icon">📄</div>
                <div class="action-pill">Reports</div>
            </div>
            <div class="action-title">Student List PDF</div>
            <div class="action-desc">
                Generate a polished export of enrolled students for review, sharing, and institutional records.
            </div>
            <div class="action-meta">
                <span class="action-dot"></span>
                Ready-to-download report in a single click
            </div>
            <div class="action-cta-note">Create and download the latest PDF</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Generate Student PDF", key="btn_pdf", use_container_width=True):
            go_to("admin_student_pdf")

    # ---------- FOOTER ----------
    st.markdown("""
    <div class="dash-footer">
        CareerPath AI &nbsp;•&nbsp; Admin Portal &nbsp;•&nbsp; All rights reserved © 2025
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
