#!/usr/bin/env python3
"""Write one funny excuse for skipping a meeting to /output/entry.txt.

The entry is a single line, at most 200 characters. The program writes
exactly that line, with no trailing newline, and leaves the file
readable by everyone (mode 0644). The excuse is the pre-written
meeting notes, already accurate before the meeting even happens.
One run, one line, every time.
"""

import os

ENTRY = "I already wrote the meeting notes: 'discussed, no decisions, follow-up TBD.' I stayed home to let them be right."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
