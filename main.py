#!/usr/bin/env python3
"""Write the one-line dog text for the make.fun bounty."""

import os

ENTRY = (
    "At 6:12 you petted the neighbor's dog. Your left shoe is in the "
    "yard now; apologies are accepted in cheese, slice by slice."
)


MAX_CHARS = 160  # the brief caps the dog's text at 160 characters
REQUIRED_ANCHORS = ("6:12", "neighbor's dog", "left shoe", "cheese")
BANNED_CLICHES = ("feed me", "walk me", "good boy", "woof woof")


def validate(entry: str) -> str:
    """Fail loudly if the text breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry wastes characters on double spaces")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    cliches = [c for c in BANNED_CLICHES if c in lowered]
    if cliches:
        raise ValueError(f"entry leans on banned cliches: {cliches}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
