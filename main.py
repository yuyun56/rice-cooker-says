#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's single line to /output/entry.txt.
The line is in the voice of the cooker: funny, touching, and brief.
"""

import os

ENTRY = (
    "You press one button and call me simple. I have steamed, warmed "
    "and waited through 900 dinners \u2014 tonight, say thank you "
    "before my lid cools."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    line = validate(ENTRY)
    print(line)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local runs without a writable /output still print the line.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    main()
