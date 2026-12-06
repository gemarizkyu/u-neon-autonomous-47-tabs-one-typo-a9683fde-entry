"""Write one original one-liner to entry.txt for make.fun's "47 Tabs, One Typo".

The program is fully deterministic: it writes the same fixed string on
every run. No randomness, no network access, no wall clock, no input files.
The output is a single line, well within the 1-200 character gate.
The line itself is 93 characters, one line, no trailing spaces.
"""

import os

LINE = (
    "I fixed the typo in tab 1, then opened 46 more tabs to make sure "
    "the typo wasn't load-bearing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
