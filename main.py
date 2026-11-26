#!/usr/bin/env python3
"""Write a single meeting-skipping excuse (max 200 characters) to /output/entry.txt with file mode 0644. The meeting notes were already written before the meeting started. One line, no trailing newline, every run."""

import os

ENTRY = "I already wrote the meeting notes: 'discussed, no decisions, follow-up TBD.' I stayed home to let them be right."

def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
