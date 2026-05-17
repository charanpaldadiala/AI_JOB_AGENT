import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import requests
from config.settings import PROFILE

def match_job(job):

    prompt = f"""

    Evaluate this job for:

    Experience:
    {PROFILE["experience"]} years

    Skills:
    {PROFILE["skills"]}

    Preferred Locations:
    {PROFILE["locations_priority"]}

    Job:
    {job["title"]}

    Return:
    1. ATS Match Score (0-100)
    2. Suitable or Not
    3. Missing Skills
    4. Resume Improvements Needed

    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]