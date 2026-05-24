import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from playwright.sync_api import sync_playwright
from config.settings import GOOGLE_CHROME_USER_DATA_DIR
from scripts.docx_resume_builder import build_resume

JOB_URL = "https://www.linkedin.com/jobs/view/data-analyst-ai-data-platform-at-everbridge-4415755203/"

test_job  = {

            "source": "LinkedIn",

            "job_title": "Data Analyst (AI & Data Platform)",

            "company": "Everbridge",

            "location": "Remote",

            "posted": "Recently",

            "job_link": JOB_URL,

            "raw_text": """
            Data Analyst (AI & Data Platform)

            Everbridge

            Remote

            SQL
            Data Analytics
            Dashboarding
            Reporting
            Automation
            AI
            Data Platform
            """
        }

def test_easy_apply():

    print("\nGenerating Tailored Resume...")

    resume_path = build_resume(test_job)

    print("\nResume Generated:")
    print(resume_path)

    with sync_playwright() as p:

        context = p.chromium.launch_persistent_context(

            user_data_dir=GOOGLE_CHROME_USER_DATA_DIR,
            channel="chrome",

            headless=False,

            args=["--profile-directory=Default"]
        )

        page = context.new_page()

        print("\nOpening Job URL...")

        page.goto(JOB_URL)

        

        page.wait_for_load_state("domcontentloaded")
        page.wait_for_selector("main")

        # Wait for page load
        page.wait_for_timeout(5000)

        print("\nCURRENT URL:")
        print(page.url)

        print("\nPAGE TITLE:")
        print(page.title())

        # Scroll page
        for _ in range(5):

            page.mouse.wheel(0, 2000)

            page.wait_for_timeout(1000)

        page.wait_for_timeout(5000)

        try:

            print("\nLooking for Easy Apply button...")

            page.wait_for_timeout(5000)

            easy_apply_btn = page.locator(
                'button:has-text("Easy Apply")'
            )

            # Fallback
            if easy_apply_btn.count() == 0:

                easy_apply_btn = page.locator(
                    'text=Easy Apply'
                )

            print("\nButton Count:")
            print(easy_apply_btn.count())

            if easy_apply_btn.count() == 0:

                print("\n❌ Easy Apply button not found")

                page.screenshot(
                    path="easy_apply_debug.png"
                )

                input("\nPress ENTER to close browser...")

                context.close()

                return

            print("\n✅ Easy Apply Found")

            easy_apply_btn.first.click()

            page.wait_for_timeout(5000)

            print("\n✅ Easy Apply Clicked")

            inputs = page.locator('input[type="file"]').count()

            print("\nFILE INPUT COUNT:")
            print(inputs)

            print("\nTrying NEXT button...")

            next_btn = page.locator(
                'button:has-text("Next")'
            )

            print("\nNEXT Count:")
            print(next_btn.count())

            if next_btn.count() > 0:

                next_btn.first.click()

                print("\n✅ NEXT CLICKED")

                page.wait_for_timeout(5000)

                page.screenshot(
                    path="after_next.png"
                )

                # DEBUG AGAIN
                print("\nCHECKING FILE INPUT AFTER NEXT...")

                inputs = page.locator(
                    'input[type="file"]'
                ).count()

                print("\nFILE INPUT COUNT:")
                print(inputs)

                if inputs > 0:

                    print("\nUploading Resume...")

                    upload_input = page.locator(
                        'input[type="file"]'
                    )

                    upload_input.set_input_files(
                        resume_path
                    )

                    page.wait_for_timeout(5000)

                    print("\nUploading Resume:")
                    print(resume_path)
                    print("\n✅ RESUME UPLOADED")

                    page.screenshot(
                        path="resume_uploaded.png"
                    )

                print("\nTrying NEXT after upload...")

                next_btn = page.locator(
                    'button:has-text("Next")'
                )

                review_btn = page.locator(
                    'button:has-text("Review")'
                )

                submit_btn = page.locator(
                    'button:has-text("Submit application")'
                )

                print("\nNEXT Count:")
                print(next_btn.count())

                print("\nREVIEW Count:")
                print(review_btn.count())

                print("\nSUBMIT Count:")
                print(submit_btn.count())

                print("\nBUTTONS AFTER NEXT:\n")

                buttons = page.locator("button").all()

                for i, btn in enumerate(buttons):

                    try:

                        text = btn.inner_text().strip()

                        if text:

                            print(f"\nBUTTON {i + 1}:")
                            print(text)

                    except:
                        pass

            page.screenshot(
                path="easy_apply_clicked.png"
            )

        except Exception as e:

            print("\n❌ TEST FAILED")
            print(e)

            page.screenshot(
                path="easy_apply_error.png"
            )

        input("\nPress ENTER to close browser...")

        context.close()


test_easy_apply()