from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


# ======================================================
# CAREER RECOMMENDATION PDF  ✅ (CAREER MODULE)
# ======================================================
def generate_career_report_pdf(results, user_skills):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50,
    )

    teal = colors.HexColor("#080808")
    body_text = colors.HexColor("#333333")

    title_style = ParagraphStyle(
        "ReportTitle",
        fontName="Helvetica-Bold",
        fontSize=22,
        textColor=teal,
        alignment=TA_CENTER,
        spaceAfter=6,
    )

    section_heading_style = ParagraphStyle(
        "SectionHeading",
        fontName="Helvetica-Bold",
        fontSize=14,
        textColor=teal,
        spaceBefore=16,
        spaceAfter=4,
    )

    skills_style = ParagraphStyle(
        "Skills",
        fontName="Helvetica",
        fontSize=11,
        textColor=teal,
        spaceAfter=8,
    )

    career_title_style = ParagraphStyle(
        "CareerTitle",
        fontName="Helvetica-Bold",
        fontSize=12,
        textColor=body_text,
        spaceBefore=14,
        spaceAfter=2,
    )

    detail_style = ParagraphStyle(
        "Detail",
        fontName="Helvetica",
        fontSize=10,
        textColor=body_text,
        leading=15,
        spaceAfter=2,
    )

    elements = []
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("Career Recommendation Report", title_style))
    elements.append(Spacer(1, 4))
    elements.append(HRFlowable(width="100%", thickness=1, color=teal, spaceAfter=10))

    elements.append(Paragraph("Your Skills", section_heading_style))
    elements.append(HRFlowable(width="100%", thickness=0.5, color=teal, spaceAfter=6))
    elements.append(Paragraph(", ".join(user_skills), skills_style))

    elements.append(Spacer(1, 6))
    elements.append(Paragraph("Top Career Matches", section_heading_style))
    elements.append(HRFlowable(width="100%", thickness=0.5, color=teal, spaceAfter=8))

    for career in results:
        elements.append(Paragraph(career["career"], career_title_style))
        elements.append(
            Paragraph(
                f"Match Score: {career['match_score']}%<br/>"
                f"Salary: {career['salary']}<br/>"
                f"Description: {career['description']}",
                detail_style,
            )
        )

    def add_background(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(colors.HexColor("#C8E6C9"))
        canvas.rect(0, 0, A4[0], A4[1], fill=True, stroke=False)
        margin = 30
        canvas.setFillColor(colors.HexColor("#F5F5F0"))
        canvas.roundRect(
            margin,
            margin,
            A4[0] - 2 * margin,
            A4[1] - 2 * margin,
            radius=8,
            fill=True,
            stroke=False,
        )
        canvas.restoreState()

    doc.build(elements, onFirstPage=add_background, onLaterPages=add_background)
    buffer.seek(0)
    return buffer.getvalue()


# ======================================================
# RESUME ANALYSIS PDF  ✅ (RESUME ANALYZER)
# ======================================================
def generate_resume_report_pdf(result):
    mint_dark = colors.HexColor("#4f9d92")
    mint_soft = colors.HexColor("#dff2ee")
    white = colors.white
    teal_text = colors.HexColor("#2f6760")
    body_text = colors.HexColor("#445652")
    muted_text = colors.HexColor("#6f8882")
    green_text = colors.HexColor("#24704f")
    orange_text = colors.HexColor("#e07050")
    border = colors.HexColor("#b7ddd7")
    light_border = colors.HexColor("#d9ebe7")

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ResumeTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=28,
        alignment=TA_CENTER,
        textColor=teal_text,
        spaceAfter=6,
    )
    subtitle_style = ParagraphStyle(
        "ResumeSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        alignment=TA_CENTER,
        textColor=muted_text,
        spaceAfter=16,
    )
    section_style = ParagraphStyle(
        "ResumeSection",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=16,
        textColor=teal_text,
        spaceAfter=8,
    )
    body_style = ParagraphStyle(
        "ResumeBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        textColor=body_text,
        spaceAfter=4,
    )
    small_style = ParagraphStyle(
        "ResumeSmall",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=muted_text,
    )
    metric_value_style = ParagraphStyle(
        "MetricValue",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=24,
        alignment=TA_LEFT,
        textColor=colors.HexColor("#203330"),
    )
    verdict_title_style = ParagraphStyle(
        "ResumeVerdictTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=teal_text,
    )
    verdict_note_style = ParagraphStyle(
        "ResumeVerdictNote",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        textColor=body_text,
    )

    match_score = result.get("match_score", 0)
    ats_score = result.get("ats_score", 0)
    matched_skills = [str(skill) for skill in result.get("matched_skills", [])]
    missing_skills = [str(skill) for skill in result.get("missing_skills", [])]
    jd_skills = [str(skill) for skill in result.get("jd_skills", [])]
    resume_skills = {str(skill).lower() for skill in result.get("resume_skills", [])}
    recommendation = str(result.get("recommendation", "Weak Match"))

    matched_count = len(matched_skills)
    missing_count = len(missing_skills)
    coverage = round((matched_count / len(jd_skills)) * 100) if jd_skills else 0

    if recommendation == "Strong Match":
        verdict_color = colors.HexColor("#ebfaf1")
        verdict_border = colors.HexColor("#b9e2c7")
        verdict_text = (
            "Strong match. Your resume already aligns well with the role and can benefit "
            "from small refinements to achievements and impact."
        )
    elif recommendation == "Moderate Match":
        verdict_color = colors.HexColor("#fff7e8")
        verdict_border = colors.HexColor("#efd08b")
        verdict_text = (
            "Moderate match. You have a good foundation, but adding missing keywords and "
            "sharper project bullets should improve the overall fit."
        )
    else:
        verdict_color = colors.HexColor("#fff0ee")
        verdict_border = colors.HexColor("#efc0ba")
        verdict_text = (
            "Weak match. There are visible gaps between your resume and this job description, "
            "so focus on role-relevant skills and clearer evidence of experience."
        )

    top_matched = matched_skills[:6] or ["No strong matched skills detected"]
    top_missing = missing_skills[:6] or ["No major missing skills detected"]

    elements = []
    elements.append(Spacer(1, 4))
    elements.append(Paragraph("Resume Analysis Report", title_style))
    elements.append(
        Paragraph(
            "A polished ATS-style summary of how your resume aligns with the selected job description.",
            subtitle_style,
        )
    )

    score_table = Table(
        [[
            [
                Paragraph("Match Score", small_style),
                Paragraph(f"{match_score}%", metric_value_style),
                Paragraph(
                    "Resume-to-job alignment based on keywords and text similarity.",
                    small_style,
                ),
            ],
            [
                Paragraph("ATS Score", small_style),
                Paragraph(f"{ats_score} / 100", metric_value_style),
                Paragraph("Weighted from skill match and semantic overlap.", small_style),
            ],
            [
                Paragraph("Skill Coverage", small_style),
                Paragraph(f"{coverage}%", metric_value_style),
                Paragraph(
                    f"{matched_count} matched and {missing_count} missing skills detected.",
                    small_style,
                ),
            ],
        ]],
        colWidths=[145, 145, 145],
    )
    score_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), white),
                ("BOX", (0, 0), (-1, -1), 1, light_border),
                ("INNERGRID", (0, 0), (-1, -1), 12, colors.transparent),
                ("ROUNDEDCORNERS", [14, 14, 14, 14]),
                ("TOPPADDING", (0, 0), (-1, -1), 16),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    elements.append(score_table)
    elements.append(Spacer(1, 18))

    elements.append(Paragraph("Skills Snapshot", section_style))
    skills_summary = Table(
        [[
            [
                Paragraph(
                    "Matched Skills",
                    ParagraphStyle(
                        "MatchedHead",
                        parent=section_style,
                        textColor=green_text,
                        spaceAfter=6,
                    ),
                ),
                Paragraph(", ".join(top_matched), body_style),
            ],
            [
                Paragraph(
                    "Missing Skills",
                    ParagraphStyle(
                        "MissingHead",
                        parent=section_style,
                        textColor=orange_text,
                        spaceAfter=6,
                    ),
                ),
                Paragraph(", ".join(top_missing), body_style),
            ],
        ]],
        colWidths=[222, 222],
    )
    skills_summary.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#eef9f3")),
                ("BACKGROUND", (1, 0), (1, 0), colors.HexColor("#fff5f2")),
                ("BOX", (0, 0), (-1, -1), 1, light_border),
                ("INNERGRID", (0, 0), (-1, -1), 10, colors.transparent),
                ("ROUNDEDCORNERS", [14, 14, 14, 14]),
                ("TOPPADDING", (0, 0), (-1, -1), 14),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    elements.append(skills_summary)
    elements.append(Spacer(1, 18))

    matched_detail_text = "<br/>".join(
        f"• {skill}" for skill in matched_skills
    ) or "• No matched skills detected."
    missing_detail_text = "<br/>".join(
        f"• {skill}" for skill in missing_skills
    ) or "• No missing skills detected."

    elements.append(Paragraph("Detailed Skill Overview", section_style))
    detail_cards = Table(
        [[
            [
                Paragraph(
                    "Skills You Already Match",
                    ParagraphStyle(
                        "MatchedDetailHead",
                        parent=section_style,
                        textColor=green_text,
                        spaceAfter=8,
                    ),
                ),
                Paragraph(
                    "These keywords are already reflected in your current resume.",
                    small_style,
                ),
                Spacer(1, 6),
                Paragraph(matched_detail_text, body_style),
            ],
            [
                Paragraph(
                    "Skills To Improve Next",
                    ParagraphStyle(
                        "MissingDetailHead",
                        parent=section_style,
                        textColor=orange_text,
                        spaceAfter=8,
                    ),
                ),
                Paragraph(
                    "Focus on these gaps first if they genuinely match your experience.",
                    small_style,
                ),
                Spacer(1, 6),
                Paragraph(missing_detail_text, body_style),
            ],
        ]],
        colWidths=[222, 222],
    )
    detail_cards.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#f6fcf8")),
                ("BACKGROUND", (1, 0), (1, 0), colors.HexColor("#fff7f4")),
                ("BOX", (0, 0), (-1, -1), 1, light_border),
                ("INNERGRID", (0, 0), (-1, -1), 10, colors.transparent),
                ("ROUNDEDCORNERS", [14, 14, 14, 14]),
                ("TOPPADDING", (0, 0), (-1, -1), 16),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 16),
                ("LEFTPADDING", (0, 0), (-1, -1), 16),
                ("RIGHTPADDING", (0, 0), (-1, -1), 16),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    elements.append(detail_cards)
    elements.append(Spacer(1, 18))

    elements.append(Paragraph("Final Verdict", section_style))
    verdict_table = Table(
        [[
            Paragraph(recommendation, verdict_title_style),
            Paragraph(verdict_text, verdict_note_style),
        ]],
        colWidths=[120, 324],
    )
    verdict_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), verdict_color),
                ("BOX", (0, 0), (-1, -1), 1, verdict_border),
                ("ROUNDEDCORNERS", [14, 14, 14, 14]),
                ("TOPPADDING", (0, 0), (-1, -1), 14),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
                ("LEFTPADDING", (0, 0), (-1, -1), 14),
                ("RIGHTPADDING", (0, 0), (-1, -1), 14),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )
    elements.append(verdict_table)
    elements.append(Spacer(1, 14))
    elements.append(
        Paragraph(
            "Tip: Prioritize missing keywords only when they genuinely match your experience and projects.",
            small_style,
        )
    )

    class GradientDoc(SimpleDocTemplate):
        def handle_pageBegin(self):
            super().handle_pageBegin()
            c = self.canv
            width, height = A4
            top = colors.HexColor("#d1ebe6")
            bottom = colors.HexColor("#edf8f5")
            steps = 60
            for i in range(steps):
                t = i / steps
                r = top.red + t * (bottom.red - top.red)
                g = top.green + t * (bottom.green - top.green)
                b = top.blue + t * (bottom.blue - top.blue)
                c.setFillColorRGB(r, g, b)
                band_h = height / steps
                c.rect(
                    0,
                    height - (i + 1) * band_h,
                    width,
                    band_h + 1,
                    fill=1,
                    stroke=0,
                )

    buffer = BytesIO()
    doc = GradientDoc(
        buffer,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=34,
        bottomMargin=34,
    )
    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()


# ======================================================
# GENERIC PDF WRAPPER  ✅ (ADMIN USE)
# ======================================================
def generate_pdf(filename, title, lines):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()
    elements = []

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=20,
        textColor=colors.HexColor("#3a7d74"),
        spaceAfter=16,
    )
    elements.append(Paragraph(title, title_style))
    elements.append(Spacer(1, 10))

    header = ["Name", "Username", "Card Access", "Status"]
    table_data = [header]

    row_statuses = []

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        name = parts[0]
        username = parts[1]
        rfid = parts[2].strip()
        status = parts[3]
        table_data.append([name, username, rfid, status])
        row_statuses.append(status)

    mint_dark = colors.HexColor("#5aa89e")
    mint_light = colors.HexColor("#d6eeeb")
    white = colors.white
    disabled_fg = colors.HexColor("#e07050")
    header_fg = colors.white
    grid_color = colors.HexColor("#b2d8d4")

    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), mint_dark),
        ("TEXTCOLOR", (0, 0), (-1, 0), header_fg),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 11),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 10),
        ("ALIGN", (2, 1), (-1, -1), "CENTER"),
        ("TOPPADDING", (0, 1), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.4, grid_color),
        ("BOX", (0, 0), (-1, -1), 0, colors.transparent),
    ]

    for i, status in enumerate(row_statuses):
        row = i + 1
        bg = mint_light if i % 2 == 0 else white
        style_cmds.append(("BACKGROUND", (0, row), (-1, row), bg))

        if status.strip().lower() == "disabled":
            style_cmds.append(("TEXTCOLOR", (3, row), (3, row), disabled_fg))

    table = Table(table_data, colWidths=[130, 130, 100, 110])
    table.setStyle(TableStyle(style_cmds))

    card_style = TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, -1), white),
            ("BOX", (0, 0), (-1, -1), 1.5, colors.HexColor("#a0cec9")),
            ("ROUNDEDCORNERS", [8, 8, 8, 8]),
            ("TOPPADDING", (0, 0), (-1, -1), 14),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
            ("LEFTPADDING", (0, 0), (-1, -1), 14),
            ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ]
    )
    card = Table([[table]], colWidths=[490])
    card.setStyle(card_style)

    elements.append(card)

    class GradientBackground(SimpleDocTemplate):
        def handle_pageBegin(self):
            super().handle_pageBegin()
            self._draw_background()

        def _draw_background(self):
            c = self.canv
            width, height = A4
            top_color = colors.HexColor("#c8e6e2")
            bottom_color = colors.HexColor("#e8f5f3")
            steps = 60
            for i in range(steps):
                t = i / steps
                r = top_color.red + t * (bottom_color.red - top_color.red)
                g = top_color.green + t * (bottom_color.green - top_color.green)
                b = top_color.blue + t * (bottom_color.blue - top_color.blue)
                c.setFillColorRGB(r, g, b)
                band_h = height / steps
                c.rect(
                    0,
                    height - (i + 1) * band_h,
                    width,
                    band_h + 1,
                    fill=1,
                    stroke=0,
                )

    buffer = BytesIO()
    doc2 = GradientBackground(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )
    doc2.build(elements)
    buffer.seek(0)
    return buffer.getvalue()
