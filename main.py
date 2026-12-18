"""Drool Timestamp: the pillow explains why you were late."""

import os

LINE = (
    "I held his head hostage twenty minutes past the alarm, officer; "
    "the drool is my timestamp."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
