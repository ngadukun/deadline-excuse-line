#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Prints the single funniest deadline excuse: one line, at most
120 characters, as required by the bounty.
"""

LINE = "My dog didn't eat my homework \u2014 he sat on my laptop and submitted a blank file with great confidence."

# The bounty caps the excuse at 120 characters; fail loudly if it ever grows.
assert len(LINE) <= 120, f"excuse is {len(LINE)} characters, over the 120 limit"


def main():
    print(LINE)


if __name__ == "__main__":
    main()
