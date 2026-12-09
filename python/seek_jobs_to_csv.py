"""SEEK jobs to a CSV file: data analyst jobs in Sydney, newest first.

    python seek_jobs_to_csv.py

Actor: https://apify.com/hbki/seek-jobs
"""
import csv

from common import run_actor

FIELDS = ["title", "company", "location", "salaryMin", "salaryMax", "salaryPeriod", "salaryCurrency",
          "workType", "listingDate", "url"]

rows = run_actor("hbki/seek-jobs", {
    "keywords": ["data analyst"],
    "market": "AU",
    "location": "All Sydney NSW",
    "sortBy": "date",
    "maxItems": 50,
})

with open("seek_jobs.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} jobs to seek_jobs.csv")
