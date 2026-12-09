// Shared helper for the examples: run an actor, wait for it, and return its rows.
import { ApifyClient } from 'apify-client';

/**
 * Runs `actor` with `input` and returns the rows of its default dataset.
 * `maxUsd` is a spending limit for the run. The actor stops saving results when it gets there.
 */
export async function runActor(actor, input, maxUsd = 1) {
    const token = process.env.APIFY_TOKEN;
    if (!token) {
        console.error('Set APIFY_TOKEN first (Apify Console > Settings > API & Integrations).');
        process.exit(1);
    }
    const client = new ApifyClient({ token });
    const run = await client.actor(actor).call(input, { maxTotalChargeUsd: maxUsd });
    if (run.status !== 'SUCCEEDED') {
        console.error(`The run of ${actor} did not succeed: ${run.status}`);
        process.exit(1);
    }
    const { items } = await client.dataset(run.defaultDatasetId).listItems();
    return items;
}
