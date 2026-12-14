"""Collect every @rfcbot command ever posted in the rust-lang GitHub orgs.

Step 1: use GitHub search to find issues/PRs whose comments mention rfcbot.
Step 2: download the comments of each of those threads.
Step 3: pull out the command lines and save them to data/commands.csv.

Everything is cached under data/, so you can stop and re-run at any time.

Usage:
    python collect.py            # full run
    python collect.py --limit 20 # quick test on 20 threads
"""

import argparse
import csv
import json
import subprocess
import time
from datetime import date
from pathlib import Path

import requests

from commands import parse_command_line, is_command_line

ORGS = ["rust-lang", "rust-lang-nursery", "rust-lang-deprecated"]
FIRST_YEAR = 2010
BOT_ACCOUNTS = {"rfcbot", "rust-rfcbot", "rust-highfive"}

DATA = Path(__file__).parent / "data"
THREADS_FILE = DATA / "threads.json"
COMMENTS_DIR = DATA / "comments"
COMMANDS_FILE = DATA / "commands.csv"


def github_session():
    token = subprocess.run(
        ["gh", "auth", "token"], capture_output=True, text=True, check=True
    ).stdout.strip()
    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {token}"
    session.headers["Accept"] = "application/vnd.github+json"
    return session


def get(session, url, params=None):
    while True:
        try:
            response = session.get(url, params=params, timeout=60)
        except (requests.ConnectionError, requests.Timeout) as error:
            print(f"  connection problem ({type(error).__name__}), retrying in 30s")
            time.sleep(30)
            continue

        if response.status_code in (403, 429) and response.headers.get("X-RateLimit-Remaining") == "0":
            reset_at = int(response.headers["X-RateLimit-Reset"])
            wait = max(reset_at - time.time(), 0) + 5
            print(f"  rate limited, waiting {wait / 60:.1f} min")
            time.sleep(wait)
            continue

        if response.status_code >= 500:
            print(f"  GitHub returned {response.status_code}, retrying in 10s")
            time.sleep(10)
            continue

        response.raise_for_status()
        return response


def month_ranges():
    today = date.today()
    for year in range(FIRST_YEAR, today.year + 1):
        for month in range(1, 13):
            start = date(year, month, 1)
            if start > today:
                return
            end = date(year + month // 12, month % 12 + 1, 1)
            yield start.isoformat(), end.isoformat()


def find_threads(session):
    if THREADS_FILE.exists():
        return json.loads(THREADS_FILE.read_text())

    threads = {}
    for org in ORGS:
        for start, end in month_ranges():
            query = f"org:{org} rfcbot in:comments created:{start}..{end}"
            page = 1
            while True:
                response = get(
                    session,
                    "https://api.github.com/search/issues",
                    {"q": query, "per_page": 100, "page": page},
                )
                result = response.json()
                for item in result["items"]:
                    repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
                    threads[f"{repo}#{item['number']}"] = {
                        "repo": repo,
                        "number": item["number"],
                        "title": item["title"],
                        "comments_url": item["comments_url"],
                    }
                time.sleep(2.2)

                if result["total_count"] >= 1000:
                    print(f"  warning: {query} has {result['total_count']} results, some may be missed")
                if page * 100 >= min(result["total_count"], 1000):
                    break
                page += 1

            print(f"{org} {start[:7]}: {len(threads)} threads so far")

    DATA.mkdir(exist_ok=True)
    THREADS_FILE.write_text(json.dumps(list(threads.values()), indent=1))
    return list(threads.values())


def download_comments(session, thread):
    cache = COMMENTS_DIR / f"{thread['repo'].replace('/', '__')}__{thread['number']}.json"
    if cache.exists():
        return json.loads(cache.read_text())

    comments = []
    url, params = thread["comments_url"], {"per_page": 100}
    while url:
        response = get(session, url, params)
        comments.extend(
            {
                "author": c["user"]["login"] if c["user"] else "ghost",
                "created_at": c["created_at"],
                "url": c["html_url"],
                "body": c["body"] or "",
            }
            for c in response.json()
        )
        url = response.links.get("next", {}).get("url")
        params = None

    COMMENTS_DIR.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(comments))
    return comments


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, help="only process this many threads")
    args = parser.parse_args()

    session = github_session()
    threads = find_threads(session)
    if args.limit:
        threads = threads[: args.limit]
    print(f"{len(threads)} threads to read")

    rows = []
    for i, thread in enumerate(threads, start=1):
        for comment in download_comments(session, thread):
            if comment["author"] in BOT_ACCOUNTS:
                continue
            for line in comment["body"].splitlines():
                if not is_command_line(line):
                    continue
                command, word_used = parse_command_line(line)
                rows.append(
                    {
                        "repo": thread["repo"],
                        "number": thread["number"],
                        "date": comment["created_at"][:10],
                        "author": comment["author"],
                        "command": command,
                        "word_used": word_used,
                        "line": line.strip()[:200],
                        "url": comment["url"],
                    }
                )
        if i % 100 == 0:
            print(f"  {i}/{len(threads)} threads read, {len(rows)} commands found")

    with COMMANDS_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["command"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"done: {len(rows)} commands saved to {COMMANDS_FILE}")


if __name__ == "__main__":
    main()
