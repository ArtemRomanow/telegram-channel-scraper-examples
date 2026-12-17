"""Export the posts of public Telegram channels to a CSV file. Python 3.9+, no packages to install.

    python export_posts.py durov telegram --limit 20
    python export_posts.py cointelegraph --keyword bitcoin --keyword ETF --days 7 --out bitcoin.csv
"""
import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

ACTOR = "artem_romanov~telegram-channels"
COLUMNS = ["date", "channelTitle", "text", "views", "reactionsTotal", "mediaType", "matchedKeywords", "url"]


def run_actor(run_input, max_usd):
    """Runs the Actor, waits for it (up to 5 minutes) and returns the rows of its dataset."""
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: Apify Console -> Settings -> API & Integrations.")
    request = urllib.request.Request(
        f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items?maxTotalChargeUsd={max_usd}",
        data=json.dumps(run_input).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=330) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"Apify answered {error.code}: {error.read().decode()[:500]}")


def cell(value):
    """One CSV cell: lists joined; text that Excel would run as a formula gets a leading apostrophe."""
    if isinstance(value, list):
        value = ", ".join(map(str, value))
    return "'" + value if isinstance(value, str) and value.startswith(("=", "+", "-", "@")) else value


def main():
    parser = argparse.ArgumentParser(description="Export posts of public Telegram channels to CSV.")
    parser.add_argument("channels", nargs="+", help="usernames or t.me links")
    parser.add_argument("--keyword", action="append", default=[], help="keep only posts with this word (repeatable)")
    parser.add_argument("--days", type=int, default=0, help="only the last N days")
    parser.add_argument("--limit", type=int, default=20, help="posts per channel")
    parser.add_argument("--max-usd", type=float, default=0.5, help="the run never charges more than this")
    parser.add_argument("--out", default="posts.csv")
    args = parser.parse_args()

    posts = run_actor(
        {
            "channels": args.channels,
            "keywords": args.keyword,
            "lastNDays": args.days,
            "maxPostsPerChannel": args.limit,
        },
        args.max_usd,
    )
    with open(args.out, "w", newline="", encoding="utf-8-sig") as file:  # the BOM makes Excel read UTF-8
        writer = csv.writer(file)
        writer.writerow(COLUMNS)
        for post in posts:
            writer.writerow([cell(post.get(column)) for column in COLUMNS])
    print(f"{len(posts)} post(s) -> {args.out}")


if __name__ == "__main__":
    main()
