"""Coles half-price specials, sorted by how much is taken off.

    python coles_specials.py

Coles changes its specials on Wednesdays, so this is a good one to put on a weekly schedule.

Actor: https://apify.com/hbki/coles-products
"""
from common import run_actor

rows = run_actor("hbki/coles-products", {
    "specials": True,
    "halfPriceOnly": True,
    "maxItems": 100,
})

specials = [row for row in rows if row.get("price") and row.get("wasPrice")]
specials.sort(key=lambda row: row["wasPrice"] - row["price"], reverse=True)

for row in specials[:20]:
    saved = row["wasPrice"] - row["price"]
    print(f"${row['price']:.2f} (was ${row['wasPrice']:.2f}, save ${saved:.2f})  {row['name']} {row.get('size') or ''}")
