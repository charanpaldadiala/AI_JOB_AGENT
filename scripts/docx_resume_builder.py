import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import json

from docx import Document
from docx2pdf import convert
from docx.shared import Pt
from docx.oxml.ns import qn

from config.settings import (
    BASE_RESUME_DOCX,
    GENERATED_DOCX_PATH,
    GENERATED_PDF_PATH
)

from scripts.ai_router import ask_ai
from scripts.resume_builder import load_career_context


def replace_placeholder(doc, placeholder, value):

    for para in doc.paragraphs:

        for run in para.runs:

            if placeholder in run.text:

                run.text = run.text.replace(
                    placeholder,
                    value
                )

                # Apply formatting ONLY to placeholder text
                run.font.name = "Calibri"
                run.font.size = Pt(10)

                run._element.rPr.rFonts.set(
                    qn('w:eastAsia'),
                    'Calibri'
                )

        # Paragraph formatting
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.line_spacing = 1


def generate_tailored_resume(job):

    career_context = load_career_context()

    prompt = f"""

    You are an expert ATS Resume Writer.

    TASK:
    Rewrite resume sections for the target role.

    IMPORTANT:
    Resume MUST stay within ONE PAGE.
    Keep skills concise and ATS-friendly.

    SUMMARY RULES:
    - NEVER use candidate name
    - Start directly with professional profile
    - Keep summary concise and recruiter-friendly
    - Maximum 3 lines
    - Focus on experience, automation, analytics, and AI skills

    Use this exact category structure:
    - Analytics & Programming
    - BI & Visualization
    - Data Practices
    - Domain
    - Other

    SKILLS RULES:
    - Keep skills concise and recruiter-friendly
    - Avoid duplicate concepts
    - Maximum 4-5 keywords per category
    - Prefer strongest and most relevant keywords only
    - Do NOT overload ATS keywords
    - Keep resume within ONE PAGE
    - Use commas instead of |
    - Follow original resume style
    
    RULES:
    - Maximum 4 bullet points per company
    - Keep concise impact-driven bullets
    - Prefer recent/relevant achievements only

    TARGET JOB:
    {job.get('raw_text', '')}

    CAREER CONTEXT:
    {career_context}

    RETURN ONLY VALID JSON:

    {{

        "summary": "",

        "analytics_skills": "SQL, MySQL, Python (Basics), Excel (Advanced)",

        "bi_skills": "Power BI, AWS QuickSight, Dashboards",

        "data_skills": "Data Cleaning, KPI Tracking, Business Analysis",

        "domain_skills": "Fintech, Insurance, Logistics, E-commerce",

        "other_skills": "Process Automation, MIS, Stakeholder Management",

        "pb_points": [],
        "zypp_points": [],
        "fk_points": [],
        "op_points": [],
        "swiggy_points": []
    }}

    """

    MAX_RETRIES = 3

    for attempt in range(MAX_RETRIES):

        try:

            print(f"\nAI Attempt {attempt + 1}")

            raw_output = ask_ai(prompt)

            if not raw_output:

                continue

            cleaned = raw_output.strip()

            cleaned = cleaned.replace("```json", "")
            cleaned = cleaned.replace("```", "")

            start = cleaned.find("{")
            end = cleaned.rfind("}") + 1

            json_text = cleaned[start:end]

            data = json.loads(json_text)

            return data

        except Exception as e:

            print("\n❌ AI Parsing Failed")
            print(e)

            print("\nRetrying...\n")

    return None


def limit_skills(skill_text, max_skills=5):

        skills = [
            skill.strip()
            for skill in skill_text.split(",")
        ]

        unique_skills = []

        for skill in skills:

            lower_skill = skill.lower()

            if lower_skill not in [
                s.lower()
                for s in unique_skills
            ]:

                unique_skills.append(skill)

        return ", ".join(unique_skills[:max_skills])


def apply_global_font(doc):

    for para in doc.paragraphs:

        for run in para.runs:

            run.font.name = "Calibri"
            run._element.rPr.rFonts.set(
                qn('w:eastAsia'),
                'Calibri'
            )

            # run.font.size = Pt(10)


def build_resume(job):

    os.makedirs(GENERATED_DOCX_PATH, exist_ok=True)
    os.makedirs(GENERATED_PDF_PATH, exist_ok=True)

    data = generate_tailored_resume(job)

    doc = Document(BASE_RESUME_DOCX)
    apply_global_font(doc)

    replace_placeholder(
        doc,
        "{{SUMMARY}}",
        data.get("summary", "")
    )

    
    analytics_skills = limit_skills(
        data.get("analytics_skills", ""),
        5
    )

    bi_skills = limit_skills(
        data.get("bi_skills", ""),
        3
    )

    data_skills = limit_skills(
        data.get("data_skills", ""),
        4
    )

    domain_skills = limit_skills(
        data.get("domain_skills", ""),
        4
    )

    other_skills = limit_skills(
        data.get("other_skills", ""),
        4
    )

    skills_text = (
        f"Analytics & Programming: {analytics_skills}\n"
        f"BI & Visualization: {bi_skills}\n"
        f"Data Practices: {data_skills}\n"
        f"Domain: {domain_skills}\n"
        f"Other: {other_skills}"
    )

    
    replace_placeholder(
        doc,
        "{{ANALYTICS_SKILLS}}",
        analytics_skills
    )

    replace_placeholder(
        doc,
        "{{BI_SKILLS}}",
        bi_skills
    )

    replace_placeholder(
        doc,
        "{{DATA_SKILLS}}",
        data_skills
    )

    replace_placeholder(
        doc,
        "{{DOMAIN_SKILLS}}",
        domain_skills
    )

    replace_placeholder(
        doc,
        "{{OTHER_SKILLS}}",
        other_skills
    )
    

    replace_placeholder(
        doc,
        "{{PB_POINTS}}",
        "\t• " + "\n\t• ".join(data.get("pb_points", [])[:4])
    )

    replace_placeholder(
        doc,
        "{{ZYPP_POINTS}}",
        "\t• " + "\n\t• ".join(data.get("zypp_points", [])[:3])
    )

    replace_placeholder(
        doc,
        "{{FK_POINTS}}",
        "\t• " + "\n\t• ".join(data.get("fk_points", [])[:3])
        
    )

    replace_placeholder(
        doc,
        "{{OP_POINTS}}",
        "\t• " + "\n\t• ".join(data.get("op_points", [])[:2])
    )

    replace_placeholder(
        doc,
        "{{SWIGGY_POINTS}}",
        "\t• " + "\n\t• ".join(data.get("swiggy_points", [])[:2])
    )

    company_name = job.get(
        "company",
        "Company"
    ).replace(" ", "_")

    docx_file = os.path.join(
        GENERATED_DOCX_PATH,
        f"{company_name}_CharanpalSingh.docx"
    )

    pdf_file = os.path.join(
        GENERATED_PDF_PATH,
        f"{company_name}_CharanpalSingh.pdf"
    )

    doc.save(docx_file)

    print(f"\n✅ DOCX Generated:\n{docx_file}")

    convert(docx_file, pdf_file)

    print(f"\n✅ PDF Generated:\n{pdf_file}")

    return pdf_file