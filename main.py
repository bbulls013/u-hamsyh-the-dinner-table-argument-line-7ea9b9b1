"""The Dinner Table Argument Line — entry writer.

Writes one plain-text sentence to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

LINE = "Nobody over twelve should cut spaghetti, so hand over the knife and twirl it like an adult."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
