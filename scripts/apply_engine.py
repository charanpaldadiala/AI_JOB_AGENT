from playwright.sync_api import sync_playwright
import time


def open_easy_apply(job):

    job_url = job.get("job_link", "")

    if not job_url:

        print("\n❌ No Job URL Found")

        return

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            channel="chrome"
        )

        page = browser.new_page()

        print(f"\nOpening Job:\n{job_url}")

        page.goto(job_url)

        time.sleep(5)

        try:

            easy_apply = page.locator(
                "button:has-text('Easy Apply')"
            )

            if easy_apply.count() > 0:

                print("\n✅ Easy Apply Available")

                easy_apply.first.click()

                time.sleep(3)

            else:

                print("\n❌ Easy Apply Not Found")

        except Exception as e:

            print("\nApply Error:", e)

        input("\nPress ENTER to close browser...")

        browser.close()