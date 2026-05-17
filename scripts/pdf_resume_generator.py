import os

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors


def create_resume_pdf(data, output_file):

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    doc = SimpleDocTemplate(
        output_file,
        pagesize=letter,
        rightMargin=30,
        leftMargin=30,
        topMargin=20,
        bottomMargin=20
    )

    styles = getSampleStyleSheet()

    # ==========================
    # CUSTOM STYLES
    # ==========================

    title_style = styles['Title']
    title_style.fontSize = 20
    title_style.leading = 24
    title_style.textColor = colors.black

    heading_style = styles['Heading2']
    heading_style.fontSize = 11
    heading_style.leading = 14
    heading_style.textColor = colors.darkblue

    body_style = styles['BodyText']
    body_style.fontSize = 9
    body_style.leading = 11

    small_style = styles['BodyText']
    small_style.fontSize = 8
    small_style.leading = 10

    story = []

    # ==========================
    # NAME
    # ==========================

    story.append(
        Paragraph(
            f"<b>{data['candidate_name'].upper()}</b>",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Analytics | Automation | Generative AI",
            body_style
        )
    )

    story.append(Spacer(1, 10))

    # ==========================
    # SUMMARY
    # ==========================

    story.append(
        Paragraph(
            "<b>PROFESSIONAL SUMMARY</b>",
            heading_style
        )
    )

    story.append(
        Paragraph(
            data.get("professional_summary", ""),
            body_style
        )
    )

    story.append(Spacer(1, 8))

    # ==========================
    # SKILLS
    # ==========================

    story.append(
        Paragraph(
            "<b>SKILLS</b>",
            heading_style
        )
    )

    skills = " | ".join(data.get("skills", []))

    story.append(
        Paragraph(
            skills,
            body_style
        )
    )

    story.append(Spacer(1, 8))

    # ==========================
    # EXPERIENCE
    # ==========================

    story.append(
        Paragraph(
            "<b>EXPERIENCE</b>",
            heading_style
        )
    )

    for exp in data.get("experience", []):

        if isinstance(exp, dict):

            company = exp.get("company", "")
            position = exp.get("position", "")
            duration = exp.get("duration", exp.get("dates", ""))

            heading = (
                f"<b>{position}</b> | "
                f"{company} | "
                f"{duration}"
            )

            story.append(
                Paragraph(
                    heading,
                    body_style
                )
            )

            achievements = (
                exp.get("achievements")
                or exp.get("responsibilities")
                or []
            )

            for achievement in achievements[:3]:

                story.append(
                    Paragraph(
                        f"• {achievement}",
                        small_style
                    )
                )

            story.append(Spacer(1, 5))

    # ==========================
    # EDUCATION
    # ==========================

    story.append(
        Paragraph(
            "<b>EDUCATION</b>",
            heading_style
        )
    )

    education = data.get("education", "")

    story.append(
        Paragraph(
            education,
            body_style
        )
    )

    doc.build(story)

    print(f"\n✅ Modern Resume Generated: {output_file}")