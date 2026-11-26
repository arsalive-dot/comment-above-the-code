#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes one funny, painfully honest line — the comment a developer left
above fragile production code — to /output/entry.txt.
"""

import os

ENTRY = ("Do not remove the sleep(3) below. I did once, and the login "
         "page died for an hour. It stays.")

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the bounty gate: 1-200 chars, single line, non-blank, UTF-8."""
    text.encode("utf-8")
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.rstrip("\n"), "entry must be a single line"


def main():
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
