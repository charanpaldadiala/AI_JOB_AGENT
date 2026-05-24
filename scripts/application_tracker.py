import csv
import os
from datetime import datetime
import pandas as pd

TRACKER_FILE = "data/applications.csv"


def track_application(
    company,
    job_title,
    source,
    ats_score,
    resume_type,
    status
):

    file_exists = os.path.isfile(TRACKER_FILE)

    with open(
        TRACKER_FILE,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "company",
                "job_title",
                "ats_score",
                "resume_type",
                "status",
                "date"
            ])

        writer.writerow([
            company,
            job_title,
            ats_score,
            resume_type,
            status,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        ])

    print("\n✅ Application Tracked")
    
def already_applied(company, job_title, source):

    if not os.path.exists(TRACKER_FILE):

        return False

    df = pd.read_csv(TRACKER_FILE)

    # Handle old CSV schema
    if "source" not in df.columns:

        df["source"] = ""

    company = company.lower().strip()
    job_title = job_title.lower().strip()
    source = source.lower().strip()

    existing = df[
        (df["company"].str.lower() == company) &
        (df["job_title"].str.lower() == job_title) &
        (df["source"].str.lower() == source)
    ]

    return not existing.empty