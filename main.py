#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt. The word is apricity:
the warmth of the sun on a cold winter's day. It lands in one
breath -- beautiful, strange and a little rare, carrying its whole
meaning with it and needing no explanation. Deterministic: the same
word every run. Pure standard library only.
"""

import os
import sys

WORD = "apricity"

MAX_CHARS = 280


def validate_word(text: str) -> None:
    """Check the entry is exactly one word, 1 to 280 characters.

    Exits non-zero with a clear error if a check fails, so a bad
    word never reaches the output file.
    """
    if not text.strip():
        print("error: word must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: word must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if text != text.strip():
        print("error: word must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if len(text.split()) != 1:
        print("error: entry must be exactly one word", file=sys.stderr)
        sys.exit(1)
    if not text.isalpha():
        print("error: entry must be a real word (letters only)",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_word(WORD)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
