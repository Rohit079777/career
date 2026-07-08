import streamlit as st

from backend.admin_logic import get_students
from backend.report_pdf import generate_pdf
from utils.navigation import go_back


def show():
    with open("assets/css/admin_student_pdf.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    students = get_students()
    lines = []
    for _, name, username, rfid, active in students:
        card_status = "Card Linked" if rfid else "Card Not Linked"
        lines.append(
            f"{name} | {username} | {card_status} | {'Active' if active else 'Disabled'}"
        )

    pdf_bytes = generate_pdf("student_list.pdf", "Student List", lines)

    st.button("<- Back", on_click=go_back)

    st.markdown(
        """
        <div class="pdf-shell">
            <div class="pdf-hero">
                <div class="pdf-icon">&#128196;</div>
                <h1 class="pdf-title">Student List PDF</h1>
            </div>
            <p class="pdf-subtitle">
                Download the latest student list as a PDF file from the current records in your system.
            </p>
            <div class="helper-box">
                <div class="helper-title">Ready to export</div>
                <div class="helper-text">
                    Click the button below to generate and download the student list PDF.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.download_button(
        label="Download Student List PDF",
        data=pdf_bytes,
        file_name="student_list.pdf",
        mime="application/pdf",
    )
