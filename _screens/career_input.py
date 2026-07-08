import streamlit as st
import streamlit.components.v1 as components
from backend.career_logic import calculate_matches
from backend.db import get_connection
from backend.report_pdf import generate_career_report_pdf
from utils.navigation import go_back, go_to


def load_career_input_css():
    with open("assets/css/career_input.css", encoding="utf-8") as f:
        css = f.read()

    card_start = "/* === CARD CSS START === */"
    card_end = "/* === CARD CSS END === */"
    page_start = "/* === PAGE CSS START === */"
    page_end = "/* === PAGE CSS END === */"

    card_css = css.split(card_start, 1)[1].split(card_end, 1)[0].strip()
    page_css = css.split(page_start, 1)[1].split(page_end, 1)[0].strip()
    return card_css, page_css


# ===================== FETCH SKILLS =====================
def get_all_skills():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT required_skills FROM careers")
    rows = cur.fetchall()
    conn.close()
    skills = set()
    for (skill_str,) in rows:
        for s in skill_str.split(","):
            skills.add(s.strip())
    return sorted(skills)


# ===================== PAGE =====================
def show():
    card_css, page_css = load_career_input_css()
    st.markdown(f"<style>{page_css}</style>", unsafe_allow_html=True)

    st.button("\u2b05 Back", on_click=go_back)
    st.title("\U0001f9e0 Enter Your Skills")
    st.markdown("AI-powered career recommendation with skill gap analysis")

    skill_options = get_all_skills()

    selected_skills = st.multiselect(
        "Select your skills",
        skill_options,
        default=st.session_state.get("user_skills", [])
    )

    if st.button("\U0001f680 Analyze My Career"):
        if not selected_skills:
            st.warning("Please select at least one skill")
            return
        st.session_state.user_skills = selected_skills
        st.session_state.results = calculate_matches(selected_skills)

    results = st.session_state.get("results", [])
    if not results:
        return

    st.markdown("## \U0001f3c6 Top 6 Matches")

    user_skills = set(s.lower() for s in st.session_state["user_skills"])
    all_results = results[:6]

    def get_missing_and_score(c):
        required = set(s.strip().lower() for s in c["required_skills"].split(","))
        missing = required - user_skills
        return missing, c["match_score"]

    def row_max_height(start, end):
        h = 480
        for c in all_results[start:end]:
            missing, score = get_missing_and_score(c)
            ch = 480
            if len(missing) > 4:
                ch += 40
            if score == 100:
                ch += 25
            h = max(h, ch)
        return h

    row1_h = row_max_height(0, 3)
    row2_h = row_max_height(3, 6)
    heights = [row1_h] * 3 + [row2_h] * 3

    rows = [st.columns(3), st.columns(3)]
    i = 0

    for row in rows:
        for col in row:
            if i >= 6:
                break

            c = all_results[i]
            missing, score = get_missing_and_score(c)
            h = heights[i]
            i += 1

            if score == 100:
                status = "\U0001f3c6 Excellent Fit"
                bar_color = "#2ecc71"
                learn_box = "You are ready \U0001f680"
                salary_html = f'<div class="salary-pill">\U0001f4b0 Estimated Salary: {c["salary"]} per annum</div>'
                learn_btn = ""
            elif score >= 80:
                status = "\U0001f947 Excellent Fit"
                bar_color = "#27ae60"
                learn_box = "Missed Skills: " + " • ".join(m.title() for m in missing)
                salary_html = ""
                learn_btn = f'<a href="{c["learn_link"]}" target="_blank" class="learn-btn">Learn Missing Skills</a>'
            elif score >= 60:
                status = "\U0001f525 Good Fit"
                bar_color = "#f39c12"
                learn_box = "Missed Skills: " + " • ".join(m.title() for m in missing)
                salary_html = ""
                learn_btn = f'<a href="{c["learn_link"]}" target="_blank" class="learn-btn">Learn Missing Skills</a>'
            else:
                status = "\u26a0\ufe0f Needs Improvement"
                bar_color = "#e74c3c"
                learn_box = "Missed Skills: " + " • ".join(m.title() for m in missing)
                salary_html = ""
                learn_btn = f'<a href="{c["learn_link"]}" target="_blank" class="learn-btn">Learn Missing Skills</a>'

            html = f"""
            <style>{card_css}</style>
            <div class="card">
                <img src="{c['image']}"/>
                <h3>{c['career']}</h3>
                <b>{status}</b>
                <div class="score">{score:.2f}%</div>
                <div class="progress-container">
                    <div class="progress-bar" style="width:{score}%; background:{bar_color};"></div>
                </div>
                <p>{c['description']}</p>
                {salary_html}
                <div class="learn-box">{learn_box}</div>
                {learn_btn}
            </div>
            """

            with col:
                components.html(html, height=h, scrolling=False)

    # ===================== BOTTOM BUTTONS =====================
    st.markdown("---")
    c1, c2 = st.columns(2)

    with c1:
        if st.button("\U0001f4ca View Career Overview", use_container_width=True):
            go_to("career_overview")

    with c2:
        pdf_bytes = generate_career_report_pdf(
            st.session_state["results"],
            st.session_state["user_skills"]
        )
        st.download_button(
            "\U0001f4c4 Download Career Report (PDF)",
            data=pdf_bytes,
            file_name="career_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
