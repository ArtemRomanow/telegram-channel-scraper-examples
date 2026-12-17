# Telegram channel scraper: examples without a Telegram account

Small scripts that read **public Telegram channels** (posts, comments, channel numbers) with no Telegram account, phone number or API ID. They call the [Telegram Channel Scraper](https://apify.com/artem_romanov/telegram-channels) on Apify, which reads the public web preview of each channel.

The scripts are free (MIT). **The scraper behind them is a paid service, and I am its author.** On Apify's Free plan it costs $2.00 per 1,000 posts, $0.50 per 1,000 comments and $3.00 per 1,000 channel profiles; that plan includes $5 of usage a month. Every script sets a maximum cost per run.

## Start

1. Create a free [Apify](https://apify.com) account and copy your token from **Settings → API & Integrations**.
2. Put it into the `APIFY_TOKEN` environment variable: `export APIFY_TOKEN=...` (PowerShell: `$env:APIFY_TOKEN = "..."`).
3. Run a script. Python 3.9+ or Node 18+ is enough, there is nothing to install.

## What is here

| I want to                                   | Run                                                                                         | Cost on the Free plan |
| ------------------------------------------- | ------------------------------------------------------------------------------------------- | --------------------- |
| Export posts to CSV for Excel               | `python python/export_posts.py durov telegram --limit 20`                                   | $0.08 for 40 posts    |
| Find posts with a word in the last 7 days   | `python python/export_posts.py cointelegraph --keyword bitcoin --days 7 --out bitcoin.csv`  | up to $0.04           |
| See only posts that are new since last time | `python python/watch_new_posts.py durov telegram`                                           | $0 when nothing is new |
| Collect the comments under posts            | `node node/comments.mjs tginfo 3 50`                                                        | up to $0.081          |
| Compare channels                            | `node node/compare-channels.mjs durov telegram tginfo`                                      | $0.009                |
| Do it with curl only                        | `bash shell/run.sh durov > posts.csv`                                                       | $0.04                 |
| Get an AI digest of new posts in Telegram   | import [`n8n/ai-digest-to-telegram.json`](n8n/ai-digest-to-telegram.json) into n8n 1.117+   | new posts only, plus your own OpenAI key |

`compare-channels.mjs` prints a table like this (17 December 2026):

| title         | subscribers | postsPerDay | avgViews  | engagementRate |
| ------------- | ----------- | ----------- | --------- | -------------- |
| Pavel Durov   | 9,690,704   | 0.65        | 2,312,500 | 0.2386         |
| Telegram News | 8,939,675   | 0.09        | 2,070,500 | 0.2316         |
| Telegram Info | 86,264      | 0.49        | 28,825    | 0.3341         |

Activity is a sample of the newest 20 posts or so. All input options and output fields are on the [scraper's page](https://apify.com/artem_romanov/telegram-channels).

## What it cannot do

- Private channels, invite links and messages in groups.
- Channels whose web preview is turned off. The run says so instead of returning an empty list.
- Files of documents and audio: the web preview has only their names. Links to photos and videos expire within hours.
- The scripts wait up to 5 minutes. For a long history, start the run on Apify and download the result there.

If you only need the newest posts of one channel and can maintain a parser yourself, `https://t.me/s/<channel>` is a plain HTML page and you do not need this service.

## Personal data

Posts can be protected by copyright, and comments contain names. What you may do with them depends on your purpose and country. `"anonymizeAuthors": true` in the input hides commenters' names.

---

Not affiliated with Telegram. The scripts and this text were written with the help of AI (Claude) and run before publishing. The n8n workflow was tested with stand-in credentials.
