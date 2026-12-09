// Remote software jobs on SEEK from the last 3 days, as JSON lines.
//
//     node seek-jobs.mjs > jobs.jsonl
//
// Actor: https://apify.com/hbki/seek-jobs
import { runActor } from './common.mjs';

const jobs = await runActor('hbki/seek-jobs', {
    keywords: ['software engineer'],
    market: 'AU',
    workArrangement: ['remote'],
    dateRange: '3',
    sortBy: 'date',
    maxItems: 50,
});

for (const job of jobs) {
    const { title, company, location, salaryMin, salaryMax, salaryCurrency, listingDate, url } = job;
    console.log(JSON.stringify({ title, company, location, salaryMin, salaryMax, salaryCurrency, listingDate, url }));
}
console.error(`${jobs.length} jobs`);
