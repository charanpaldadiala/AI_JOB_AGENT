import json

from scripts.ai_router import ask_ai

def optimize_resume(job):

    prompt = f"""

    You are an ATS Resume Optimization Expert.

    Analyze this job.

    Job:
    {job['raw_text']}

    Candidate:
    - 6 years Analytics experience
    - SQL
    - Excel
    - Dashboards
    - Automation
    - Python
    - Generative AI
    - Multi-Agent Systems

    Return ONLY valid JSON.

    {{
        "ats_score": 85,
        "apply": "YES",
        "missing_keywords": [],
        "resume_summary": "",
        "cover_letter": ""
    }}

    """

    raw_output = ask_ai(prompt)

    if raw_output is None:

        return None

    try:

        cleaned = raw_output.strip()

        # Remove markdown blocks
        cleaned = cleaned.replace("```json", "")
        cleaned = cleaned.replace("```", "")

        # Fix invalid escapes
        cleaned = cleaned.replace("\\\n", "")
        cleaned = cleaned.replace("\\", "\\\\")

        start = cleaned.find("{")
        end = cleaned.rfind("}") + 1

        json_text = cleaned[start:end]

        try:
            parsed = json.loads(json_text)

        except Exception:

            # Emergency cleanup
            json_text = json_text.replace("\n", " ")

            parsed = json.loads(json_text)

        return parsed

    except Exception as e:

        print("\nJSON Parsing Error:", e)

        print("\nRAW OUTPUT:")
        print(raw_output)

        return None