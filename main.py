#!/usr/bin/env python3
"""One-liner entry: the restart popup that ignores your deadline.

Contract (stdlib only, fully deterministic):
  * the entry is exactly one line of at most 199 characters;
  * it is written, plus a trailing newline, to ``entry.txt`` inside
    ``$MAKEFUN_OUTPUT_DIR`` when that variable is set and non-empty,
    otherwise ``/output`` when that directory exists, otherwise
    ``./out/`` (created on demand);
  * the same line, and nothing else, goes to stdout;
  * a failed self-check reports to stderr and exits nonzero.
"""
import os
import sys

MAX_CHARS = 199
TEXT = "Restart Required: 'Remind me later' was decorative — with 40 unsaved tabs and a deadline in 10 minutes, enjoy 47 minutes of '98% done' to move one search icon."


def pick_destination():
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR", "")
    if chosen.strip():
        return chosen
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(".", "out")


def validate(text):
    problems = []
    if not text:
        problems.append("empty entry")
    if "\n" in text or "\r" in text:
        problems.append("entry spans multiple lines")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return problems


def run():
    errors = validate(TEXT)
    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1
    folder = pick_destination()
    target = os.path.join(folder, "entry.txt")
    try:
        os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(TEXT + "\n")
    except OSError as exc:
        print(f"error: cannot write {target}: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
