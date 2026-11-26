"""Painfully honest out-of-office auto-reply.

Writes the single-sentence reply to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm out until Monday, December 7 \u2014 your email isn't lost, it's "
    "214th in line behind 213 people who emailed first, and I'll reply in "
    "the order they arrived, so please don't send a follow-up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
