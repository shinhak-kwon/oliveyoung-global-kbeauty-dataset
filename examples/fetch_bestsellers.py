"""Fetch Olive Young Global K-Beauty bestsellers via Apify Actor (monove/oliveyoung-global-scraper).

Usage:
    export APIFY_TOKEN="your_apify_token"
    python3 examples/fetch_bestsellers.py --max-items 50 --out bestsellers.csv
"""
import argparse
import csv
import json
import os
import sys
import urllib.request


ACTOR_ID = "monove~oliveyoung-global-scraper"


def fetch_bestsellers(token: str, max_items: int = 50, include_details: bool = False) -> list[dict]:
    url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?token={token}&memory=1024"
    payload = json.dumps({
        "mode": "bestsellers",
        "maxItems": max_items,
        "includeDetails": include_details,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch Olive Young Global bestsellers via Apify")
    parser.add_argument("--max-items", type=int, default=50)
    parser.add_argument("--include-details", action="store_true")
    parser.add_argument("--out", default="oliveyoung_bestsellers.csv")
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Error: set APIFY_TOKEN environment variable (free tier: https://apify.com/monove/oliveyoung-global-scraper)", file=sys.stderr)
        sys.exit(1)

    items = fetch_bestsellers(token, max_items=args.max_items, include_details=args.include_details)
    if not items:
        print("No items returned.", file=sys.stderr)
        sys.exit(1)

    fieldnames = list(items[0].keys())
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(items)
    print(f"Saved {len(items)} K-Beauty products to {args.out}")


if __name__ == "__main__":
    main()
