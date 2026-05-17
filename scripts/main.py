import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from linkedin_scraper import fetch_linkedin_jobs
from naukri_scraper import fetch_naukri_jobs
from ats_optimizer import optimize_resume
# from scripts.resume_modifier import modify_resume
# from scripts.pdf_generator import generate_pdf
# from scripts.resume_builder import generate_optimized_resume
# from scripts.pdf_resume_generator import create_resume_pdf
from config.settings import MASTER_RESUME_PATH, GENERATED_RESUME_PATH
from scripts.apply_engine import open_easy_apply
from scripts.docx_resume_builder import build_resume

def run():

    all_jobs = []

    linkedin_jobs = fetch_linkedin_jobs()
    print("\nLinkedIn scraping completed")
    print(linkedin_jobs[:2])
    
    naukri_jobs = fetch_naukri_jobs()

    all_jobs.extend(linkedin_jobs)
    all_jobs.extend(naukri_jobs)

    # for job in all_jobs:
    for job in all_jobs[:2]:

        print("\n===================================")

        print(f"Job URL: {job.get('job_link', '')}")
        print(f"Job Title: {job.get('job_title', '')}")
        print(f"Company: {job.get('company', '')}")
        print(f"Posted: {job.get('posted', '')}")

        result = optimize_resume(job)

        print("\nAI ATS ANALYSIS:\n")
        print(result)

        # Intelligent Apply Filter
        if result is None:

            print("\n❌ AI Parsing Failed")
            continue

        ats_score = result.get("ats_score", 0)
        apply_decision = result.get("apply", "NO")

        print(f"\nATS Score: {ats_score}")
        print(f"Apply Decision: {apply_decision}")

        if ats_score >= 85 and apply_decision == "YES":

            print("\n🔥 HIGH MATCH - Generating Tailored Resume")

            # open_easy_apply(job)

            # resume_data = generate_optimized_resume(job)

            # if resume_data:

            #     company_name = job.get("company", "Unknown_Company")

            #     safe_company = company_name.replace(" ", "_")

            #     output_file = os.path.join(
            #         GENERATED_RESUME_PATH,
            #         f"{safe_company}_tailored_resume.pdf"
            #     )

            build_resume(job)

        elif ats_score >= 75:

            print("\n✅ GOOD MATCH - Use Base Resume")

        else:

            print("\n❌ SKIP THIS JOB")

if __name__ == "__main__":
    run()