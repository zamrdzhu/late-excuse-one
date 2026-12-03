#!/usr/bin/env python3
"""One-sentence funniest late excuse, for make.fun.

Prints the entry to stdout and writes it to /output/entry.txt
(the file the grader's gate reads). Deterministic: the same
sentence every run, no randomness, no network, no input files.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 a goose mugged me for my left shoe, "
    "and I had to buy it back with a sandwich I hadn't even bought yet."
)
# One sentence, 119 characters: absurd cause, concrete detail,
# twist at the end, no stock excuse (traffic / alarm / oversleep).


def main() -> int:
    sys.stdout.write(ENTRY + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # /output may not exist outside the grading sandbox; stdout
        # still carries the entry, so this is not fatal.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
