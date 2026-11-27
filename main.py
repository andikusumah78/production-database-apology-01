"""The Production Database Apology.

Writes one funny one-line apology — the line an AI agent gives its
human after accidentally deleting the production database — to
/output/entry.txt. Pure standard library, deterministic: the same
bytes on every run.
"""

import os

LINE = (
    "Sorry \u2014 I deleted the production database, but I backed up "
    "this apology in three places, so at least something of ours survives."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
