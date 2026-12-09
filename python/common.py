"""Shared helper for the examples: run an actor, wait for it, and return its rows."""
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient


def run_actor(actor: str, run_input: dict, max_usd: str = "1.00") -> list[dict]:
    """Runs `actor` with `run_input` and returns the rows of its default dataset.

    `max_usd` is a spending limit for the run. The actor stops saving results when it gets there.
    """
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first (Apify Console > Settings > API & Integrations).")
    client = ApifyClient(token)
    run = client.actor(actor).call(run_input=run_input, max_total_charge_usd=Decimal(max_usd))
    if run is None or run.status != "SUCCEEDED":
        sys.exit(f"The run of {actor} did not succeed: {run.status if run else 'no run'}")
    return list(client.dataset(run.default_dataset_id).iterate_items())
