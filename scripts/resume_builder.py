import json

from scripts.ai_router import ask_ai

from config.settings import CAREER_CONTEXT_PATH


def load_career_context():

    with open(
        CAREER_CONTEXT_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


def generate_optimized_resume(job):

    career_context = load_career_context()

    prompt = f"""

    You are an expert ATS Resume Writer and Career Strategist.

    TASK:
    Create a STRICT ONE PAGE ATS-FRIENDLY RESUME.

    IMPORTANT RULES:
    - Prioritize recent and relevant experience.
    - Rewrite experience points dynamically
    - Tailor achievements to the target role
    - Emphasize relevant tools and business impact
    - Add ATS keywords naturally
    - Keep all experience truthful
    - No fake achievements
    - Keep concise one-page structure
    - Focus on measurable impact
    - Focus on analytics + automation + AI

    TARGET JOB TITLE:
    {job.get('job_title', '')}

    COMPANY:
    {job.get('company', '')}

    POSTED:
    {job.get('posted', '')}

    FULL JOB CONTEXT:
    {job.get('raw_text', '')}

    COMPLETE CAREER CONTEXT:
    {career_context}

    RETURN ONLY VALID JSON:

    {{
        "candidate_name": "",
        "professional_summary": "",
        "skills": [],
        "experience": [
            {{
                "company": "",
                "position": "",
                "duration": "",
                "achievements": []
            }}
        ],
        "education": "",
        "keywords_added": [],
        "cover_letter": ""
    }}

    """

    raw_output = ask_ai(prompt)

    if raw_output is None:

        return None

    try:

        cleaned = raw_output.strip()

        cleaned = cleaned.replace("```json", "")
        cleaned = cleaned.replace("```", "")

        start = cleaned.find("{")
        end = cleaned.rfind("}") + 1

        json_text = cleaned[start:end]

        parsed = json.loads(json_text)

        return parsed

    except Exception as e:

        print("\nResume JSON Parsing Error:", e)

        print("\nRAW OUTPUT:")
        print(raw_output)

        return None