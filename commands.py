"""Turn an "@rfcbot ..." line into a command name, the same way rfcbot does.

Mirrors rust-lang/rfcbot-rs src/github/command.rs:
- a command line starts with "@rfcbot" or "@rust-rfcbot" (after trimming)
- an optional leading ":" is ignored
- "fcp" or "pr" can come first ("@rfcbot fcp merge"), or be left out ("@rfcbot merge")
- every command accepts several spellings ("merge", "merged", "merging", "merges")
"""

MENTIONS = ("@rfcbot", "@rust-rfcbot")

SPELLINGS = {
    "fcp merge": ["merge", "merged", "merging", "merges"],
    "fcp close": ["close", "closed", "closing", "closes"],
    "fcp postpone": ["postpone", "postponed", "postponing", "postpones"],
    "fcp cancel": ["cancel", "canceled", "canceling", "cancels"],
    "reviewed": ["reviewed", "review", "reviewing", "reviews"],
    "concern": ["concern", "concerned", "concerning", "concerns"],
    "resolve": ["resolve", "resolved", "resolving", "resolves"],
    "poll": [
        "ask", "asked", "asking", "asks",
        "poll", "polled", "polling", "polls",
        "query", "queried", "querying", "queries",
        "inquire", "inquired", "inquiring", "inquires",
        "quiz", "quizzed", "quizzing", "quizzes",
        "survey", "surveyed", "surveying", "surveys",
    ],
}

COMMAND_FOR_WORD = {word: command for command, words in SPELLINGS.items() for word in words}


def is_command_line(line):
    return line.strip().startswith(MENTIONS)


def parse_command_line(line):
    """Return (command, word_used). command is "unrecognised" if rfcbot would reject it."""
    text = line.strip()
    for mention in MENTIONS:
        while text.startswith(mention):
            text = text[len(mention):]

    words = text.strip().lstrip(":").split()
    if not words:
        return "unrecognised", ""

    first = words[0]

    if first == "f?":
        return "f? (feedback request)", "f?"

    if first in ("fcp", "pr"):
        if len(words) < 2:
            return "unrecognised", first
        word = words[1]
        prefix = first + " "
    else:
        word = first
        prefix = ""

    command = COMMAND_FOR_WORD.get(word, "unrecognised")
    return command, prefix + word
