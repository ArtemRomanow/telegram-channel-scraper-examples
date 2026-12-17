#!/usr/bin/env bash
# The newest 20 posts of a channel as CSV, with curl only: ./run.sh durov > posts.csv
set -euo pipefail
: "${APIFY_TOKEN:?Set APIFY_TOKEN first: Apify Console -> Settings -> API & Integrations}"
channel="${1:-durov}"
curl --fail-with-body -sS -X POST \
    "https://api.apify.com/v2/acts/artem_romanov~telegram-channels/run-sync-get-dataset-items?format=csv&view=overview&maxTotalChargeUsd=0.2" \
    -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
    -d "{\"channels\": [\"$channel\"], \"maxPostsPerChannel\": 20}"
