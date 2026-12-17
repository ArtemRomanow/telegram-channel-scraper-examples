"""Print only the posts published since the last time you ran this. Python 3.9+, no packages to install.

    python watch_new_posts.py durov telegram --keyword update

The first run prints the newest posts. Later runs print what is new: put it into cron or Task Scheduler.
The memory lives in your Apify account under the monitor's name, so the script itself keeps no files.
"""
import argparse

from export_posts import run_actor


def main():
    parser = argparse.ArgumentParser(description="Print new posts of public Telegram channels.")
    parser.add_argument("channels", nargs="+")
    parser.add_argument("--keyword", action="append", default=[])
    parser.add_argument("--name", default="examples-watch", help="one name per watch list")
    parser.add_argument("--limit", type=int, default=10, help="posts per channel and run")
    parser.add_argument("--max-usd", type=float, default=0.2)
    args = parser.parse_args()

    posts = run_actor(
        {
            "channels": args.channels,
            "keywords": args.keyword,
            "onlyNewPosts": True,
            "monitorName": args.name,
            "maxPostsPerChannel": args.limit,
        },
        args.max_usd,
    )
    for post in posts:
        text = " ".join((post.get("text") or "(no text)").split())
        print(f"{post['date'][:16]}  {post['channelTitle']}  {post['url']}\n    {text[:200]}")
    print(f"{len(posts)} new post(s)")


if __name__ == "__main__":
    main()
