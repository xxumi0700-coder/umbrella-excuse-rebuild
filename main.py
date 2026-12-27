"""Umbrella excuse rebuild entry for make.fun."""

import os

SENTENCE = (
    "You bought me for $3 at a gas station; the miracle isn't that "
    "I broke, it's that I made it to the rain."
)


def excuse() -> str:
    """Return the umbrella's one-sentence excuse."""
    return SENTENCE


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the excuse to the entry file and return it."""
    text = excuse()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(write_entry())
