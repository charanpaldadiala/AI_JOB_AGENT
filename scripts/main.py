import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from linkedin_scraper import fetch_linkedin_jobs
from scripts.naukri_scraper import fetch_naukri_jobs
from ats_optimizer import optimize_resume
# from scripts.resume_modifier import modify_resume
# from scripts.pdf_generator import generate_pdf
# from scripts.resume_builder import generate_optimized_resume
# from scripts.pdf_resume_generator import create_resume_pdf
from config.settings import MASTER_RESUME_PATH, GENERATED_RESUME_PATH, BLOCKED_COMPANIES
from scripts.apply_engine import open_easy_apply
from scripts.docx_resume_builder import build_resume
from scripts.application_tracker import track_application
from scripts.application_tracker import (
    track_application,already_applied)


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

        company_name = job.get(
            "company",
            ""
        ).lower().strip()

        job_title = job.get(
            "job_title",
            ""
        ).lower().strip()


        # ====================================
        # BLOCKED COMPANIES
        # ====================================

        if company_name in BLOCKED_COMPANIES:

            print(f"\n🚫 Skipping Blocked Company: {company_name}")

            continue


        # ====================================
        # DUPLICATE APPLICATION CHECK
        # ====================================

        if already_applied(
            company_name,
            job_title,
            job.get("source", "")
        ):

            print(f"\n⚠️ Already Applied: {company_name}")

            continue

        print("\n===================================")

        print(f"Job URL: {job.get('job_link', '')}")
        print(f"Job Title: {job.get('job_title', '')}")
        print(f"Source: {job.get('source', '')}")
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

            # Generate the tailored resume first, then call easy apply
            pdf_file = build_resume(job)

            if not pdf_file:
                print("\n❌ Failed to generate resume PDF")
                continue

            if job.get("source") == "LinkedIn":
                open_easy_apply(
                    job,
                    pdf_file
                )

            track_application(
                company=job.get("company", ""),
                job_title=job.get("job_title", ""),
                source=job.get("source", ""),
                ats_score=ats_score,
                resume_type="Tailored Resume",
                status="READY"
            )

            

        elif ats_score >= 75:

            track_application(
                company=job.get("company", ""),
                job_title=job.get("job_title", ""),
                source=job.get("source", ""),
                ats_score=ats_score,
                resume_type="Original Resume",
                status="READY"
            )
            print("\n✅ GOOD MATCH - Use Base Resume")

        else:

            print("\n❌ SKIP THIS JOB")

if __name__ == "__main__":
    run()