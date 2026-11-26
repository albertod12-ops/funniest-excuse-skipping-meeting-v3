#!/usr/bin/env python3
"""Write the v3 excuse for skipping a pointless meeting.

The excuse lands in /output/entry.txt as one line, no trailing newline,
and anyone can read it (mode 0644) — the same output on every run.
"""

import os

EXCUSE = (
    "I already wrote the meeting notes: 'discussed, no decisions, "
    "follow-up TBD.' I stayed home to let them be right."
)
OUT = "/output/entry.txt"


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
