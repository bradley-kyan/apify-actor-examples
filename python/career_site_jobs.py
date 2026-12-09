"""Open jobs at a list of companies, whichever career site system each one uses.

    python career_site_jobs.py

Give company names, websites or board URLs. The actor works out whether the company is on Greenhouse,
Lever, Ashby, Workday or one of the other systems it reads.

Actor: https://apify.com/hbki/career-site-jobs
"""
from collections import Counter

from common import run_actor

rows = run_actor("hbki/career-site-jobs", {
    "companies": ["NVIDIA", "stripe.com", "https://jobs.lever.co/spotify"],
    "keywords": ["engineer"],
    "maxItemsPerCompany": 20,
    "maxItems": 60,
})

for company, count in Counter(row["company"] for row in rows).most_common():
    print(f"{company}: {count} jobs")

for row in rows[:10]:
    print(f"- {row['title']} | {row['company']} | {row.get('location')} | {row['url']}")
