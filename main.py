#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Prints the single funniest deadline excuse: one line, at most
120 characters, as required by the bounty.
"""

import os

LINE = "My dog didn't eat my homework \u2014 he sat on my laptop and submitted a blank file with great confidence."

# The bounty caps the excuse at 120 characters; fail loudly if it ever grows.
assert len(LINE) <= 120, f"excuse is {len(LINE)} characters, over the 120 limit"


def write_entry_file():
    # The judge compares entries by the file /output/entry.txt, so write the
    # exact same line there as well as printing it to stdout.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    write_entry_file()
    print(LINE)


if __name__ == "__main__":
    main()
