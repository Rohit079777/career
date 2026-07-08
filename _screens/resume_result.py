import html

import streamlit as st

from backend.report_pdf import generate_resume_report_pdf
from utils.navigation import go_back


def _safe_list(values):
    return [str(value) for value in values or []]


def _render_skill_tags(skills, tag_class, empty_text, empty_class="empty-note"):
    if not skills:
        return f'<div class="{empty_class}">{html.escape(empty_text)}</div>'
    return "".join(
        f'<span class="{tag_class}">{html.escape(skill)}</span>' for skill in skills
    )


def show():
    with open("assets/css/resume_result.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    st.button("<- Back", on_click=go_back)

    result = st.session_state.get("resume_result")
    if not result:
        st.error("No resume analysis data found.")
        return

    match_score = int(result.get("match_score", 0))
    ats_score = int(result.get("ats_score", 0))
    matched_skills = _safe_list(result.get("matched_skills"))
    missing_skills = _safe_list(result.get("missing_skills"))
    jd_skills = _safe_list(result.get("jd_skills"))
    resume_skills = _safe_list(result.get("resume_skills"))
    resume_skill_set = {skill.lower() for skill in resume_skills}
    recommendation = str(result.get("recommendation", "Weak Match"))
    analysis_source = str(result.get("analysis_source", "groq_api"))
    feedback = str(result.get("feedback", ""))

    if recommendation == "Strong Match":
        verdict_class = "verdict-box verdict-strong"
        verdict_text = (
            "Your resume is strongly aligned with this role. Keep the current structure,"
            " and focus on sharpening achievements with measurable impact."
        )
    elif recommendation == "Moderate Match":
        verdict_class = "verdict-box verdict-moderate"
        verdict_text = (
            "Your resume has a solid base, but a few targeted improvements can improve"
            " ATS performance and make the fit more obvious."
        )
    else:
        verdict_class = "verdict-box verdict-weak"
        verdict_text = (
            "There is a visible gap between your resume and the job description."
            " Adding relevant skills and clearer project evidence should be the next step."
        )

    matched_count = len(matched_skills)
    missing_count = len(missing_skills)
    coverage = round((matched_count / len(jd_skills)) * 100) if jd_skills else 0

    improvement_tips = []
    if missing_skills:
        improvement_tips.append(
            f"Add these missing keywords where genuinely applicable: {', '.join(missing_skills[:5])}."
        )
    if ats_score < 75:
        improvement_tips.append(
            "Use standard headings like Skills, Projects, Experience, and Education for better ATS parsing."
        )
    if match_score < 80:
        improvement_tips.append(
            "Rewrite project bullets to mirror the job description with stronger action verbs and measurable outcomes."
        )
    improvement_tips.append(
        "Keep your most relevant tools, internships, and domain projects near the top of the resume."
    )

    matched_tags = _render_skill_tags(
        matched_skills,
        "skill-chip matched",
        "No matching skills were detected in the current resume.",
    )
    missing_tags = _render_skill_tags(
        missing_skills,
        "skill-chip missing",
        "No major skill gaps were detected for this job description.",
    )

    st.markdown(
        """
        <div class="result-shell">
            <div class="hero-card">
                <div class="eyebrow">Resume analysis summary</div>
                <h1 class="hero-title">See how well your resume lines up with the role.</h1>
                <p class="hero-subtitle">
                    This report combines ATS-style skill coverage and text similarity so you can spot
                    alignment, gaps, and the fastest improvement areas before applying.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if analysis_source == "groq_api":
        st.success("Groq API analysis used successfully.")
    elif analysis_source == "local_fallback":
        st.warning(feedback or "Groq API was not used. Showing local fallback analysis.")
    elif analysis_source == "pdf_text_missing":
        st.error(feedback)

    metric_cols = st.columns(3)
    metric_data = [
        (
            "Match Score",
            f"{match_score}%",
            "Overall resume-to-job alignment based on extracted keywords and content similarity.",
            match_score,
        ),
        (
            "ATS Score",
            f'{ats_score}<span style="font-size:1rem; color:#8aa09a;"> / 100</span>',
            "Weighted from skill match and text overlap to estimate ATS readability and relevance.",
            ats_score,
        ),
        (
            "Skill Coverage",
            f"{coverage}%",
            f"{matched_count} matched skills and {missing_count} missing skills identified from the job description.",
            coverage,
        ),
    ]
    for col, (label, value, meta, progress) in zip(metric_cols, metric_data):
        with col:
            st.markdown(
                f"""
                <div class="metric-strip">
                    <div class="metric-card">
                        <div class="metric-label">{label}</div>
                        <div class="metric-value">{value}</div>
                        <div class="metric-meta">{meta}</div>
                        <div class="progress-track"><div class="progress-fill" style="width: {progress}%;"></div></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        f"""
        <div class="insight-grid">
            <div class="section-card">
                <div class="section-title">Matched Skills</div>
                <div class="section-copy">These are the skills already reflected in your resume and recognized against the job description.</div>
                <div class="chip-wrap">{matched_tags}</div>
            </div>
            <div class="section-card">
                <div class="section-title">Missing Skills</div>
                <div class="section-copy">These are the biggest gaps to review and add only if they truly match your experience.</div>
                <div class="chip-wrap">{missing_tags}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="insight-grid">
            <div class="section-card">
                <div class="section-title">Final Verdict</div>
                <div class="section-copy">Recommendation based on the current ATS and match score combination.</div>
                <div class="{verdict_class}">{html.escape(recommendation)}. {html.escape(verdict_text)}</div>
            </div>
            <div class="section-card">
                <div class="section-title">How The Score Works</div>
                <div class="section-copy">This gives the user a quick explanation instead of leaving the scoring logic hidden.</div>
                <div class="info-panel">
                    ATS score is estimated using skill match weightage of 70% and text similarity weightage of 30%.
                    Higher alignment usually means better keyword coverage and clearer resume relevance.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="section-card">
            <div class="section-title">Next Best Improvements</div>
            <div class="section-copy">Instead of a basic table, this section highlights what should be fixed first for better resume quality.</div>
            <div class="insight-grid">
                <div class="info-panel">
                    <div style="font-weight:800; margin-bottom:10px; color:#335d55;">Priority Focus</div>
                    <ul class="focus-list">
                        <li>Add the most important missing keywords naturally inside skills, projects, and internship bullets.</li>
                        <li>Move your strongest role-relevant experience closer to the top half of the resume.</li>
                        <li>Improve bullet points with measurable outcomes so the fit feels stronger to both ATS and recruiter.</li>
                    </ul>
                </div>
                <div class="snapshot-grid">
                    <div class="snapshot-card">
                        <div class="snapshot-value">{matched_count}</div>
                        <div class="snapshot-label">Skills already aligned with the current job description.</div>
                    </div>
                    <div class="snapshot-card">
                        <div class="snapshot-value">{missing_count}</div>
                        <div class="snapshot-label">Keywords still missing and worth reviewing before applying.</div>
                    </div>
                    <div class="snapshot-card">
                        <div class="snapshot-value">{len(jd_skills)}</div>
                        <div class="snapshot-label">Total extracted skills considered from the job description.</div>
                    </div>
                    <div class="snapshot-card">
                        <div class="snapshot-value">{recommendation}</div>
                        <div class="snapshot-label">Current recommendation status based on score combination.</div>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div class='section-card'>"
        "<div class='section-title'>Resume Improvement Tips</div>"
        "<div class='section-copy'>Use these suggestions as a practical checklist before your next application.</div>"
        "<ul class='tips-list'>"
        + "".join(f"<li>{html.escape(tip)}</li>" for tip in improvement_tips)
        + "</ul>"
        + "</div>",
        unsafe_allow_html=True,
    )

    pdf_payload = {
        **result,
        "skill_match_table": [
            {
                "Skill": skill,
                "Status": "Present" if skill.lower() in resume_skill_set else "Missing",
            }
            for skill in jd_skills
        ],
    }
    pdf_bytes = generate_resume_report_pdf(pdf_payload)

    st.download_button(
        label="Download Resume Analysis PDF",
        data=pdf_bytes,
        file_name="resume_analysis_report.pdf",
        mime="application/pdf",
        use_container_width=True,
    )
