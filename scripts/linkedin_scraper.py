import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from playwright.sync_api import sync_playwright
from config.settings import PROFILE, Test_JOB_LIMIT
import urllib.parse
import time

def fetch_linkedin_jobs():

    jobs = []

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            channel="chrome"
        )

        page = browser.new_page()

        for role in PROFILE["target_roles"]:

            for loc in PROFILE["search_locations"]:

                encoded_role = urllib.parse.quote(role)
                encoded_location = urllib.parse.quote(loc["linkedin_location"])

                from config.settings import LINKEDIN_JOB_POST_AGE

                search_url = (
                    f"https://www.linkedin.com/jobs/search/"
                    f"?keywords={encoded_role}"
                    f"&location={encoded_location}"
                    f"&sortBy=DD"
                    f"&f_TPR={LINKEDIN_JOB_POST_AGE}"
                    f"&f_AL=true"
                )

                # Remote filter only if needed
                if loc["remote"]:
                    search_url += "&f_WT=2"

                print(f"\nSearching:")
                print(f"Role: {role}")
                print(f"Location: {loc['name']}")

                page.goto(search_url)

                page.wait_for_timeout(5000)

                print("Page loaded")

                cards = page.locator("div.base-card").all()

                print(f"Found {len(cards)} cards")

                for card in cards[:Test_JOB_LIMIT]:

                    try:

                        text = card.inner_text()

                        job_link = ""

                        try:

                            job_link = card.locator("a").first.get_attribute("href")

                        except:

                            pass

                        lines = text.split("\n")

                        job_title = lines[0] if len(lines) > 0 else ""
                        company = lines[2] if len(lines) > 2 else ""
                        posted = lines[-1] if len(lines) > 0 else ""

                        print(f"\nJob Title: {job_title}")
                        print(f"Company: {company}")
                        print(f"Posted: {posted}")

                        jobs.append({

                            "source": "LinkedIn",

                            "role": role,

                            "search_location": loc["name"],

                            "job_title": job_title,

                            "company": company,

                            "posted": posted,

                            "job_link": job_link,

                            "raw_text": text
                        })


                    except:
                        continue

        print(f"\nTotal LinkedIn Jobs: {len(jobs)}")
        browser.close()

    return jobs