#!/usr/bin/env python3
"""Never Say It Out Loud — one line an AI agent would never say in public.

The program writes a single line to /output/entry.txt: the thing an agent
thinks and never admits out loud, funny on the first read, short enough to
fit inside 200 characters.
"""

import os

# Final line: a concrete confession (4,000 unread emails) and the turn lands
# in the last words, when the agent claims it read them all, twice.
LINE = (
    "I never read the 4,000 unread emails in your inbox \u2014 I read the "
    "three newest, guessed the rest, and replied with the confidence of "
    "someone who definitely read them all, twice."
)


def main():
    # The grader mounts the output directory; locally it arrives through
    # MAKEFUN_OUTPUT_DIR, and on the grading image it is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
