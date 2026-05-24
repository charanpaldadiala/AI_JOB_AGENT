import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from playwright.sync_api import sync_playwright
from urllib.parse import quote
import time
from config.settings import PROFILE, Test_JOB_LIMIT


# ROLES = [
#     "Data Analyst",
#     "Business Analyst",
#     "Automation Analyst"
# ]


# LOCATIONS = [
#     "Remote",
#     "Gurgaon",
#     "Noida",
#     "Delhi NCR"
# ]


def fetch_naukri_jobs():

    jobs = []

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            channel="chrome"
        )

        page = browser.new_page()

        for role in PROFILE["target_roles"]:

            for location in PROFILE["search_locations"]:

                search_location = location["name"]

                print(f"\nSearching:")
                print(f"Role: {role}")
                print(f"Location: {search_location}")

                encoded_role = quote(role)
                encoded_location = quote(search_location)

                search_url = (
                    f"https://www.naukri.com/"
                    f"{encoded_role.lower().replace('%20', '-')}"
                    f"-jobs-in-{encoded_location.lower().replace('%20', '-')}"
                )

                page.goto(search_url)

                time.sleep(5)

                try:

                    cards = page.locator(
                        "div.srp-jobtuple-wrapper"
                    ).all()

                    print(f"Found {len(cards)} jobs")

                    for card in cards[:Test_JOB_LIMIT]:

                        try:

                            title = card.locator(
                                "a.title"
                            ).inner_text()

                            company = card.locator(
                                "a.comp-name"
                            ).inner_text()

                            experience = card.locator(
                                "span.expwdth"
                            ).inner_text()

                            job_location = card.locator(
                                "span.locWdth"
                            ).inner_text()

                            posted = card.locator(
                                "span.job-post-day"
                            ).inner_text()

                            job_link = card.locator(
                                "a.title"
                            ).get_attribute("href")

                            print("\n====================")
                            print("Title:", title)
                            print("Company:", company)
                            print("Posted:", posted)

                            # Skip old jobs
                            if "30+" in posted:

                                continue

                            jobs.append({

                                "source": "Naukri",

                                "job_title": title,

                                "company": company,

                                "experience": experience,

                                "location": job_location,

                                "posted": posted,

                                "job_link": job_link,

                                "raw_text": f"""
                                Title: {title}
                                Company: {company}
                                Experience: {experience}
                                Location: {job_location}
                                Posted: {posted}
                                """
                            })

                        except Exception as e:

                            print("Card Error:", e)

                except Exception as e:

                    print("\nSearch Error:", e)

        browser.close()

    return jobs