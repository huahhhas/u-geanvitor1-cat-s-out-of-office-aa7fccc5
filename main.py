#!/usr/bin/env python3
"""Cat's Out-of-Office entry: writes one funny line to /output/entry.txt.

The joke: a deadpan corporate auto-reply voice colliding with cat
priorities. The human is on vacation, the cat has claimed the forbidden
counter, and incoming email gets the classic cat treatment - knocked
off the table for later consideration.
"""
import os

LINE = (
    "Thank you for your email. My human is on vacation and I am on the "
    "counter; your message has been knocked off the table for later "
    "consideration."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
