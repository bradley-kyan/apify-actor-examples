"""Open US federal IT contract opportunities set aside for small businesses, soonest deadline first.

    python sam_gov_set_asides.py

A NAICS prefix such as 5415 matches every code under it (541511, 541512 and so on).

Actor: https://apify.com/hbki/sam-gov-opportunities
"""
from common import run_actor

rows = run_actor("hbki/sam-gov-opportunities", {
    "naicsCodes": ["5415"],
    "setAsides": ["SBA"],
    "noticeTypes": ["o", "k"],
    "activeOnly": True,
    "maxItems": 50,
})

rows = [row for row in rows if row.get("responseDeadline")]
rows.sort(key=lambda row: row["responseDeadline"])

for row in rows:
    print(f"{row['responseDeadline'][:10]}  {row['agency']}\n    {row['title']}\n    {row['url']}")
