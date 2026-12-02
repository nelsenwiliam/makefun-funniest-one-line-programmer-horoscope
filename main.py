#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line (156 characters, no trailing newline)
to entry.txt. Pure standard library; no input, no network, no randomness:
every run produces byte-identical output.
"""

import os

LINE = (
    "Saturn enters your sprint planning this week: the ticket you "
    "estimated at two points will take two sprints, two reorgs, and "
    "one apology email to the client."
)


def _destinations():
    """Candidate output directories, best first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield "out"


def _validate(line):
    """The gate allows 1 to 159 characters of non-blank UTF-8 text."""
    if not 1 <= len(line) <= 159:
        raise ValueError("horoscope must be 1-159 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("horoscope must not be only whitespace")
    line.encode("utf-8")
    return line


def main():
    text = _validate(LINE)
    last_error = None
    for directory in _destinations():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return
        except OSError as exc:  # read-only or missing dir: try the next one
            last_error = exc
            continue
    raise last_error


if __name__ == "__main__":
    main()
