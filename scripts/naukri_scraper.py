import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import requests
from bs4 import BeautifulSoup
from config.settings import PROFILE
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
}

def fetch_naukri_jobs():

    jobs = []

    for role in PROFILE["target_roles"]:

        role_url = role.replace(" ", "-")

        url = f"https://www.naukri.com/{role_url}-jobs"

        response = requests.get(url, headers=headers)

        soup = BeautifulSoup(response.text, "html.parser")

        articles = soup.find_all("article")

        for article in articles[:15]:

            title = article.text[:200]

            jobs.append({
                "source": "Naukri",
                "title": title
            })

    return jobs