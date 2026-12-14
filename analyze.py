"""Read data/commands.csv and write report.md with the usage tables.

Usage:
    python analyze.py
"""

import csv
import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
COMMANDS_FILE = HERE / "data" / "commands.csv"
COMMENTS_DIR = HERE / "data" / "comments"
REPORT_FILE = HERE / "report.md"
RFCBOT_ACCOUNTS = {"rfcbot", "rust-rfcbot"}

COMMAND_ORDER = [
    "fcp merge", "fcp close", "fcp postpone", "fcp cancel",
    "reviewed", "concern", "resolve", "poll", "f? (feedback request)", "unrecognised",
]
RECENT_YEARS = 2


def load_rows():
    with COMMANDS_FILE.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    return "\n".join(lines)


def overview(rows):
    this_year = date.today().year
    recent_from = str(this_year - RECENT_YEARS + 1)
    by_command = defaultdict(list)
    for row in rows:
        by_command[row["command"]].append(row)

    out = []
    for command in COMMAND_ORDER:
        uses = by_command.get(command, [])
        if not uses:
            continue
        recent = [r for r in uses if r["date"] >= recent_from]
        out.append([
            f"`{command}`",
            len(uses),
            len(recent),
            len({r["author"] for r in recent}),
            min(r["date"] for r in uses),
            max(r["date"] for r in uses),
        ])
    headers = ["Command", "Uses (all time)", f"Uses since {recent_from}", f"People since {recent_from}", "First used", "Last used"]
    return table(headers, out)


def per_year(rows):
    counts = Counter((row["date"][:4], row["command"]) for row in rows)
    years = sorted({row["date"][:4] for row in rows})
    commands = [c for c in COMMAND_ORDER if any(c == row["command"] for row in rows)]
    out = [[year] + [counts.get((year, c), 0) for c in commands] for year in years]
    return table(["Year"] + [f"`{c}`" for c in commands], out)


def per_repo(rows, top=12):
    recent_from = str(date.today().year - RECENT_YEARS + 1)
    recent = [r for r in rows if r["date"] >= recent_from]
    by_repo = defaultdict(Counter)
    for row in recent:
        by_repo[row["repo"]][row["command"]] += 1
    ranked = sorted(by_repo.items(), key=lambda item: -sum(item[1].values()))[:top]
    out = [
        [repo, sum(c.values()), c["fcp merge"], c["reviewed"], c["concern"], c["resolve"], c["poll"]]
        for repo, c in ranked
    ]
    return table(["Repo", "All commands", "merge", "reviewed", "concern", "resolve", "poll"], out)


def spellings(rows):
    counts = Counter((row["command"], row["word_used"]) for row in rows if row["command"] != "unrecognised")
    out = [[f"`{command}`", f"`{word}`", n] for (command, word), n in counts.most_common()]
    return table(["Command", "Written as", "Times"], out)


def unrecognised_examples(rows, limit=15):
    bad = [r for r in rows if r["command"] == "unrecognised"]
    first_words = Counter(r["word_used"] for r in bad)
    out = [[f"`{word or '(empty)'}`", n] for word, n in first_words.most_common(limit)]
    return table(["First word after @rfcbot", "Times"], out)


def checkbox_reviews(rows):
    """Compare ticked boxes in rfcbot's status comment with explicit `@rfcbot reviewed` commands."""
    reviewed_commands = Counter((r["repo"], r["number"]) for r in rows if r["command"] == "reviewed")
    per_year = defaultdict(lambda: [0, 0, 0])

    for path in COMMENTS_DIR.glob("*.json"):
        comments = json.loads(path.read_text())
        status = [c for c in comments if c["author"] in RFCBOT_ACCOUNTS and "* [" in c["body"]]
        if not status:
            continue
        last = status[-1]
        ticked = last["body"].count("* [x] @")
        repo_part, number = path.stem.rsplit("__", 1)
        repo = repo_part.replace("__", "/")
        year = last["created_at"][:4]
        per_year[year][0] += 1
        per_year[year][1] += ticked
        per_year[year][2] += reviewed_commands.get((repo, number), 0)

    out = []
    for year in sorted(per_year):
        threads, ticked, commands = per_year[year]
        by_checkbox = max(ticked - commands, 0)
        share = f"{100 * by_checkbox / ticked:.0f}%" if ticked else "-"
        out.append([year, threads, ticked, commands, share])
    headers = ["Year", "Threads with an rfcbot status comment", "Members ticked", "`@rfcbot reviewed` commands", "Ticked without a command (approx.)"]
    return table(headers, out)


def main():
    rows = load_rows()
    sections = [
        "# rfcbot command usage in rust-lang",
        f"Generated {date.today().isoformat()} from {len(rows)} command lines in "
        f"{len({(r['repo'], r['number']) for r in rows})} issues/PRs.",
        "## Overview",
        overview(rows),
        "## Uses per year",
        per_year(rows),
        f"## Most active repos (last {RECENT_YEARS} years)",
        per_repo(rows),
        "## Reviews: checkbox vs command",
        "rfcbot also accepts a review when a team member ticks their box in rfcbot's status comment "
        "(see `update_poll_response_status` and the FCP equivalent in `src/github/nag.rs`). "
        "This compares ticked boxes in the latest status comment of each thread with explicit `@rfcbot reviewed` commands.",
        checkbox_reviews(rows),
        "## How each command is written",
        spellings(rows),
        "## Lines rfcbot would not recognise",
        unrecognised_examples(rows),
        "## Method and limits",
        "\n".join([
            "- Threads found with GitHub search (`org:<org> rfcbot in:comments`), month by month, then every issue comment downloaded.",
            "- A command is a comment line starting with `@rfcbot` or `@rust-rfcbot`, parsed the same way as `src/github/command.rs` in rfcbot-rs.",
            "- Only issue/PR conversation comments are read; PR review comments and review bodies are not.",
            "- Comments are read as they are today, so edited or deleted comments show their latest state.",
            "- Comments by bot accounts are skipped when counting commands.",
            "- Checkbox reviews are estimated per thread from rfcbot's latest status comment; members who are ticked automatically "
            "(e.g. the proposer) make the estimate a little high.",
        ]),
    ]
    REPORT_FILE.write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    print(f"wrote {REPORT_FILE}")


if __name__ == "__main__":
    main()
