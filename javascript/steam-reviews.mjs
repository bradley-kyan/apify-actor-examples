// The newest negative Steam reviews of a game, with the hours played when the review was written.
//
//     node steam-reviews.mjs 620
//
// The argument is the Steam app ID or the store page URL. 620 is Portal 2.
// Actor: https://apify.com/hbki/steam-reviews
import { runActor } from './common.mjs';

const app = process.argv[2] ?? '620';

const reviews = await runActor('hbki/steam-reviews', {
    appIds: [app],
    languages: ['english'],
    reviewType: 'negative',
    maxReviewsPerApp: 100,
    maxItems: 100,
});

for (const review of reviews.slice(0, 20)) {
    console.log(`\n${review.date} | ${review.playtimeAtReviewHours} h played | ${review.helpfulVotes} helpful`);
    console.log(review.text);
}
console.error(`${reviews.length} negative reviews of ${reviews[0]?.appName ?? app}`);
