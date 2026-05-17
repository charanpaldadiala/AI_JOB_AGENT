from scripts.ai_router import ask_ai

def modify_resume(job, master_resume):

    prompt = f"""

    You are an expert ATS Resume Writer.

    JOB DESCRIPTION:
    {job['title']}

    CURRENT RESUME:
    {master_resume}

    TASKS:
    1. Improve ATS matching
    2. Add relevant keywords naturally
    3. Improve professional summary
    4. Highlight analytics + GenAI skills
    5. Mention automation and AI agents
    6. Keep it professional and concise

    RETURN:

    RESUME:
    <optimized resume>

    COVER LETTER:
    <cover letter>

    """

    response = ask_ai(prompt)

    return response