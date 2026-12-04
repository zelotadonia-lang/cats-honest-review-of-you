"""One Line Only: Your Cat's Honest Review of You.

A cat grades its human in one line of at most 120 characters,
written to /output/entry.txt. Every run prints the same bytes.
"""

import os

TEXT = "He feeds me at six, forgets by seven, and wonders why I hold a 3am performance review on his bare ankle."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
