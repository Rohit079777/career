import streamlit as st
import plotly.express as px
from utils.navigation import go_back


def show():
    with open("assets/css/career_overview.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    st.button("\u2b05 Back", on_click=go_back)
    st.title("\U0001f4ca Career Overview Dashboard")

    results = st.session_state.get("results", [])
    if not results:
        st.warning("No career data available")
        return

    top = results[:7]

    careers = [c["career"] for c in top]
    scores = [c["match_score"] for c in top]

    # Chart background color matched with the page
    chart_bg = "#e8f5f0"

    def apply_bg(fig):
        fig.update_layout(
            paper_bgcolor=chart_bg,
            plot_bgcolor=chart_bg,
            font=dict(family="sans-serif")
        )
        return fig

    # ===================== 1. BAR =====================
    fig1 = px.bar(
        x=careers, y=scores,
        title="\U0001f4ca Match Score Comparison (Bar)",
        color=careers,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    st.plotly_chart(apply_bg(fig1), use_container_width=True)

    # ===================== 2. PIE =====================
    fig2 = px.pie(
        names=careers, values=scores,
        title="\U0001f967 Career Match Distribution (Pie)",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    st.plotly_chart(apply_bg(fig2), use_container_width=True)

    # ===================== 3. LINE =====================
    fig3 = px.line(
        x=careers, y=scores,
        markers=True,
        title="\U0001f4c8 Match Score Trend (Line)",
        color_discrete_sequence=["#ff5722"]
    )
    st.plotly_chart(apply_bg(fig3), use_container_width=True)

    # ===================== 4. AREA =====================
    fig4 = px.area(
        x=careers, y=scores,
        title="\U0001f4c9 Skill Coverage Area",
        color_discrete_sequence=["#8e44ad"]
    )
    st.plotly_chart(apply_bg(fig4), use_container_width=True)

    # ===================== 5. SCATTER =====================
    fig5 = px.scatter(
        x=careers, y=scores,
        size=scores,
        title="\U0001f535 Match Score Scatter",
        color=careers,
        color_discrete_sequence=px.colors.qualitative.Dark24
    )
    st.plotly_chart(apply_bg(fig5), use_container_width=True)

    # ===================== 6. RADAR =====================
    fig6 = px.line_polar(
        r=scores, theta=careers,
        line_close=True,
        title="\U0001f578\ufe0f Career Match Radar"
    )
    fig6.update_traces(fill="toself", line_color="#16a085")
    st.plotly_chart(apply_bg(fig6), use_container_width=True)

    # ===================== 7. FUNNEL =====================
    fig7 = px.funnel(
        x=scores, y=careers,
        title="\U0001f680 Career Suitability Funnel",
        color_discrete_sequence=["#2980b9"]
    )
    st.plotly_chart(apply_bg(fig7), use_container_width=True)
