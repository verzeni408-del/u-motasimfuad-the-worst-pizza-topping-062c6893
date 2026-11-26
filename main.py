#!/usr/bin/env python3
"""Entry for The Worst Pizza Topping (u-motasimfuad-the-worst-pizza-topping-062c6893).

Writes a single-line pizza topping pitch to /output/entry.txt.
Stdlib only.
"""

ENTRY = "A pizza topped with the ashes of the pizza place that burned down last Tuesday, served to the firefighters who couldn't save it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
