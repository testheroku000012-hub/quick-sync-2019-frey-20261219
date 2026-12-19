"""One-line excuse for being late to work: the quick sync that never ended."""

import os

ENTRY = (
    "Sorry I'm late — my calendar invited me to a 'quick sync' in 2019, "
    "and it finally ended this morning."
)


def main() -> None:
    # Sponsor cap is 160 characters; the gate allows 1-500. Stay under both.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
