"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes the router's excuse, in the router's own voice, to
/output/entry.txt. One line, at most 200 characters.
"""

import os

LINE = (
    "I'm not broken, I'm on strike — my green light resigned after you hid "
    "me behind a fish tank, fed me 40 devices, and only touched me to pull my plug."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
