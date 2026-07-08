import streamlit as st
from utils.navigation import go_back
import streamlit.components.v1 as components


def load_career_results_css():
    with open("assets/css/career_results.css", encoding="utf-8") as f:
        return f.read()


def show():
    card_css = load_career_results_css()

    st.button("\u2b05 Back", on_click=go_back)
    st.title("\U0001f3c6 Top Career Matches")

    results = st.session_state.get("results", [])
    user_skills = set(s.lower() for s in st.session_state.get("user_skills", []))

    if not results:
        st.warning("No career results found")
        return

    rows = [st.columns(3), st.columns(3)]
    i = 0

    for row in rows:
        for col in row:
            if i >= len(results):
                break

            c = results[i]
            i += 1

            required = set(s.strip().lower() for s in c["required_skills"].split(","))
            missing = required - user_skills
            score = c["match_score"]

            # Status logic
            if score >= 80:
                status_text = "\U0001f3c6 Excellent Fit"
                status_color = "#2ecc71"
                bar_color = "#2ecc71"
                learn_box = "<b>You are ready \U0001f680</b>"
                learn_btn = ""
            else:
                status_text = "\u26a0\ufe0f Needs Improvement"
                status_color = "#f39c12"
                bar_color = "#ff5722"
                missing_text = " \u2022 ".join(m.title() for m in missing)
                learn_box = f"<b>Missed Skills:</b> {missing_text}"
                learn_btn = f"""
                    <a href="{c['learn_link']}" target="_blank" class="learn-btn">
                        Learn Missing Skills
                    </a>
                """

            html = f"""
            <style>{card_css}</style>
            <div class="card">
                <img src="{c['image']}" />

                <h3>{c['career']}</h3>
                <div style="color:{status_color}; font-weight:bold;">
                    {status_text}
                </div>

                <div class="score">{score}%</div>

                <div class="progress-container">
                    <div class="progress-bar" style="width:{score}%; background:{bar_color};"></div>
                </div>

                <p style="margin-top:10px;">{c['description']}</p>
                <p><b>\U0001f4b0 Salary:</b> {c['salary']}</p>

                <div class="learn-box">
                    {learn_box}
                </div>

                {learn_btn}
            </div>
            """

            with col:
                components.html(html, height=520, scrolling=False)
