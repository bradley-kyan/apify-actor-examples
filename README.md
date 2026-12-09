# Apify actor examples

These are small Python and JavaScript examples for the scrapers that I build and maintain on [Apify Store](https://apify.com/hbki). Each example runs one actor through Apify's API, waits for it to finish and then does something simple with the rows, such as saving a CSV file or sorting a list.

I wrote them as starting points to copy from, since the actors have more inputs than the examples use. Each actor's page lists all of its inputs, with more examples.

## What you need

- An Apify account. The free plan should be enough for every example here.
- Your API token, from Apify Console under Settings > API & Integrations, in the `APIFY_TOKEN` environment variable.
- Python 3.10 or newer, or Node.js 20 or newer.

```bash
export APIFY_TOKEN=apify_api_...
```

## Python

```bash
cd python
pip install -r requirements.txt
python seek_jobs_to_csv.py
```

| Example | What it does | Actor |
| --- | --- | --- |
| `seek_jobs_to_csv.py` | Data analyst jobs in Sydney from SEEK, newest first, saved as a CSV file with the salary as numbers | [SEEK Jobs Scraper](https://apify.com/hbki/seek-jobs) |
| `career_site_jobs.py` | Open engineering jobs at a list of companies, given by name, website or board URL, with a count per company | [Career Site Jobs Scraper](https://apify.com/hbki/career-site-jobs) |
| `coles_specials.py` | Coles half-price specials, sorted by how many dollars are taken off | [Coles Products, Prices & Specials Scraper](https://apify.com/hbki/coles-products) |
| `google_play_reviews.py` | The newest 1 and 2 star reviews of an Android app | [Google Play Reviews Scraper](https://apify.com/hbki/google-play-reviews) |
| `sam_gov_set_asides.py` | Open US federal IT contract opportunities set aside for small businesses, soonest deadline first | [SAM.gov Contract Opportunities Scraper](https://apify.com/hbki/sam-gov-opportunities) |

## JavaScript

```bash
cd javascript
npm install
node seek-jobs.mjs > jobs.jsonl
```

| Example | What it does | Actor |
| --- | --- | --- |
| `seek-jobs.mjs` | Remote software jobs on SEEK from the last 3 days, as JSON lines | [SEEK Jobs Scraper](https://apify.com/hbki/seek-jobs) |
| `steam-reviews.mjs` | The newest negative reviews of a Steam game, with the hours played | [Steam Reviews Scraper](https://apify.com/hbki/steam-reviews) |

## What a run costs

The actors charge per result saved, plus a small fee per run start. Every example sets a low **Maximum results** (50 to 200), so a run should cost between 2 and 15 cents at the Free plan prices, which the free plan's $5 of monthly usage covers.

Also, the helper in `common.py` and `common.mjs` sets a spending limit of $1 on each run, so that a changed input can't cost more than that. Raise the limit if you raise the results.

Prices can change, and the current price of each actor is on its page.

## All the actors

Jobs from company career sites:

- [Career Site Jobs Scraper (Any ATS)](https://apify.com/hbki/career-site-jobs)
- [Greenhouse Jobs Scraper](https://apify.com/hbki/greenhouse-jobs)
- [Lever Jobs Scraper](https://apify.com/hbki/lever-jobs)
- [Ashby Jobs Scraper](https://apify.com/hbki/ashby-jobs)
- [Workday Jobs Scraper](https://apify.com/hbki/workday-jobs)

Job boards:

- [SEEK Jobs Scraper (Australia & New Zealand)](https://apify.com/hbki/seek-jobs)
- [JobStreet Jobs Scraper (MY, SG, PH, ID)](https://apify.com/hbki/jobstreet-jobs)
- [JobsDB Jobs Scraper (Hong Kong & Thailand)](https://apify.com/hbki/jobsdb-jobs)
- [MyCareersFuture Jobs Scraper (Singapore)](https://apify.com/hbki/mycareersfuture-jobs)
- [StepStone Jobs Scraper (Germany, Austria & Belgium)](https://apify.com/hbki/stepstone-jobs)
- [Dice Jobs Scraper (US Tech Jobs)](https://apify.com/hbki/dice-jobs)
- [Built In Jobs Scraper (US Tech & Startup Jobs)](https://apify.com/hbki/builtin-jobs)
- [Remote Jobs Scraper (Remote OK, We Work Remotely, Jobicy)](https://apify.com/hbki/remote-jobs)

Stores and supermarkets:

- [Coles Products, Prices & Specials Scraper](https://apify.com/hbki/coles-products)
- [Shopify & WooCommerce Products Scraper](https://apify.com/hbki/store-products)

App stores and games:

- [App Store Scraper (Apps, Charts & Keyword Ranks)](https://apify.com/hbki/app-store-scraper)
- [App Store Reviews Scraper](https://apify.com/hbki/app-store-reviews)
- [Google Play Scraper (Apps, Charts & Keyword Ranks)](https://apify.com/hbki/google-play-scraper)
- [Google Play Reviews Scraper](https://apify.com/hbki/google-play-reviews)
- [Steam Store Scraper (Games & Regional Prices)](https://apify.com/hbki/steam-store-scraper)
- [Steam Reviews Scraper](https://apify.com/hbki/steam-reviews)

Government tenders:

- [SAM.gov Contract Opportunities Scraper](https://apify.com/hbki/sam-gov-opportunities)
- [EU TED Tenders Scraper](https://apify.com/hbki/ted-tenders)

## Notes

The actors only read public, logged-out pages and APIs, and they don't collect people's names, emails or phone numbers. I'm not affiliated with any of the sites that they read.

I checked every input and field in these examples against the actors' schemas, but I have not run all of them end to end yet. If an example or an actor doesn't work, please open an issue here or on the actor's Issues tab on Apify.

The examples are MIT licensed. The source code of the actors is not in this repo.
