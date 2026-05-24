import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from playwright.sync_api import sync_playwright
import time
from config.settings import GOOGLE_CHROME_USER_DATA_DIR


def open_easy_apply(job, resume_path):

    with sync_playwright() as p:

        context = p.chromium.launch_persistent_context(

            user_data_dir=GOOGLE_CHROME_USER_DATA_DIR,

           channel="chrome",

            headless=False,

            args=["--profile-directory=Default"]
        )

        page = context.new_page()

        print("\nOpening Job URL...")

        page.goto(job["job_link"])

        page.wait_for_timeout(5000)

        page.mouse.wheel(0, 1000)

        page.wait_for_timeout(2000)

        print("\nCURRENT URL:")
        print(page.url)

        print("\nPAGE TITLE:")
        print(page.title())

        current_url = page.url

        print("\nCURRENT URL:")
        print(current_url)

        try:

            easy_apply_btn = page.locator(
                'button.jobs-apply-button'
            )

            print("\nEasy Apply Button Count:")
            print(easy_apply_btn.count())

            easy_apply_btn.first.click()

            page.wait_for_timeout(3000)

            print("\n✅ Easy Apply Opened")

        except Exception as e:

            print("\n❌ Easy Apply Button Not Found")
            print(e)

            page.screenshot(
                path="easy_apply_error.png"
            )

            print("\nKeeping browser open for debugging...")

            input("\nPress ENTER to close browser...")

            context.close()

            return
        
        print(easy_apply_btn.first.inner_text()) # Debugging line to check button text

        # -----------------------------------
        # Upload Resume
        # -----------------------------------

        try:

            upload_input = page.locator(
                'input[type="file"]'
            )

            upload_input.set_input_files(
                resume_path
            )

            page.wait_for_timeout(3000)

            print("\n✅ Resume Uploaded")

        except Exception as e:

            print("\n❌ Resume Upload Failed")
            print(e)


        # -----------------------------------
        # AUTO APPLY FLOW
        # -----------------------------------

        try:

            while True:

                page.wait_for_timeout(3000)

                print("\n===== CHECKING APPLY STATE =====")

                # -----------------------------------
                # NEXT BUTTON
                # -----------------------------------

                next_btn = page.locator(
                    'button:has-text("Next")'
                )

                print("NEXT count:", next_btn.count())

                if next_btn.count() > 0:

                    print("\n➡️ Clicking NEXT")

                    next_btn.first.click()

                    continue


                # -----------------------------------
                # REVIEW BUTTON
                # -----------------------------------

                review_btn = page.locator(
                    'button:has-text("Review")'
                )

                print("REVIEW count:", review_btn.count())

                if review_btn.count() > 0:

                    print("\n📝 Clicking REVIEW")

                    review_btn.first.click()

                    continue


                # -----------------------------------
                # SUBMIT BUTTON
                # -----------------------------------

                submit_btn = page.locator(
                    'button:has-text("Submit application")'
                )

                print("SUBMIT count:", submit_btn.count())

                if submit_btn.count() > 0:

                    print("\n🚀 SUBMITTING APPLICATION")

                    submit_btn.first.click()

                    print("\n✅ APPLICATION SUBMITTED")

                    break


                # -----------------------------------
                # FOLLOW COMPANY CHECKBOX
                # -----------------------------------

                follow_checkbox = page.locator(
                    'label:has-text("to stay up to date")'
                )

                if follow_checkbox.count() > 0:

                    try:

                        follow_checkbox.click()

                        print("\n☑️ Unchecked follow company")

                    except:
                        pass


                # -----------------------------------
                # UNKNOWN STATE
                # -----------------------------------

                print("\n⚠️ Unknown form state")

                page.screenshot(
                    path="debug_easy_apply.png"
                )

                print("\nCurrent URL:")
                print(page.url)

                print("\nPage Title:")
                print(page.title())

                break

        except Exception as e:

            print("\n❌ Auto Apply Failed")
            print(e)


        # -----------------------------------
        # KEEP BROWSER OPEN
        # -----------------------------------

        input("\nPress ENTER to close browser...")

        context.close()