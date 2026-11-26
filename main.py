#!/usr/bin/env python3
"""Write the entry line for make.fun's "The Comment Above the Code" bounty.

The program writes exactly one line to /output/entry.txt: an original,
painfully honest comment a developer might leave above fragile production
code. Standard library only, deterministic: two runs write identical bytes.
"""

import os

LINE = "# The tests pass only because the test and the bug share the same typo."

# The gate refuses anything over 200 characters, so fail loudly here
# instead of shipping an entry the judge never sees.
MAX_LENGTH = 200

OUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(LINE) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(LINE)} characters, over the {MAX_LENGTH} limit"
        )
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
