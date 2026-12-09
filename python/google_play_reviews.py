"""1 and 2 star Google Play reviews of an app, to see what people complain about.

    python google_play_reviews.py com.spotify.music

Actor: https://apify.com/hbki/google-play-reviews
"""
import sys

from common import run_actor

app_id = sys.argv[1] if len(sys.argv) > 1 else "com.spotify.music"

rows = run_actor("hbki/google-play-reviews", {
    "appIds": [app_id],
    "countries": ["us"],
    "stars": ["1", "2"],
    "sortBy": "newest",
    "maxReviewsPerApp": 200,
    "maxItems": 200,
})

print(f"{len(rows)} low reviews of {app_id}")
for row in rows[:15]:
    version = row.get("appVersion") or "unknown version"
    print(f"\n{row['rating']} stars, {row['date']}, {version}\n{row['text']}")
