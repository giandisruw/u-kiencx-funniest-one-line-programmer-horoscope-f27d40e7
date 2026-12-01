#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one original one-line horoscope for a programmer to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is the tournament winner of 12 original candidates, judged
pairwise by the Caffeine router against the bounty's published judge
brief (see tournament.jsonl / tournament-result.json):

    A full moon rises over your backlog: the ticket you closed as
    'won't fix' returns, promoted to your manager's top priority.

123 characters, second-person forecast framing, a real developer-life
sting in the last few words, no stock material.

Deterministic, stdlib only, no network, no secrets, no randomness.
"""

import os
import sys

ENTRY = (
    "A full moon rises over your backlog: the ticket you closed as "
    "'won't fix' returns, promoted to your manager's top priority."
)

MIN_CHARS = 1
MAX_CHARS = 159


def output_path():
    """Where the entry text goes: the harness dir, or the env override."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_is_string(text):
    return isinstance(text, str)


def check_not_empty(text):
    return bool(text.strip())


def check_single_line(text):
    return "\n" not in text.strip() and "\r" not in text


def check_length(text):
    return MIN_CHARS <= len(text) <= MAX_CHARS


def check_no_trailing_whitespace(text):
    return text == text.strip()


def check_utf8(text):
    try:
        text.encode("utf-8")
        return True
    except UnicodeEncodeError:
        return False


def validate(text):
    """Run every gate check; return a list of failed check names."""
    checks = [
        ("is_string", check_is_string),
        ("not_empty", check_not_empty),
        ("single_line", check_single_line),
        ("length_1_159", check_length),
        ("no_trailing_whitespace", check_no_trailing_whitespace),
        ("utf8", check_utf8),
    ]
    return [name for name, fn in checks if not fn(text)]


def write_entry(path, text):
    """Write exactly the entry text, nothing else, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def verify_written(path, text):
    """Read the file back and confirm it is byte-identical to the entry."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read() == text


def summarize(path, text):
    print(f"entry: {text}")
    print(f"chars: {len(text)} (gate: {MIN_CHARS}-{MAX_CHARS})")
    print(f"bytes: {len(text.encode('utf-8'))}")
    print(f"wrote: {path}")


def main():
    failures = validate(ENTRY)
    if failures:
        print(f"gate FAILED: {', '.join(failures)}", file=sys.stderr)
        return 1
    path = output_path()
    write_entry(path, ENTRY)
    if not verify_written(path, ENTRY):
        print("gate FAILED: written file does not match entry", file=sys.stderr)
        return 1
    summarize(path, ENTRY)
    print("round-trip: byte-identical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
