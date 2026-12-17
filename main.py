#!/usr/bin/env python3
"""Last Cookie Excuse — a one-line comedy entry.

Writes exactly one line (plus a single trailing newline) to
/output/entry.txt when run. Deterministic, stdlib only.
The joke leans on a flimsy alibi: a label turned into an authority
nobody dares to contradict, least of all on Christmas Eve.
"""

import os

ENTRY = "The label said 'Santa's share' \u2014 and I wasn't about to argue with Santa on Christmas Eve."

# The whole routine: make sure the output folder exists, then write the line.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
