#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Writes one subject line for a bug report whose reporter is obviously
the one at fault. The judge brief rewards, in order: a laugh any
ordinary reader gets from the situation itself, a blunder that is
unmistakable from the line alone, one-breath sharpness with the turn
on the last words, and concrete fresh detail over a stock joke.
"""

import os

# Revised after testing the first draft (a triple-escalation lockout
# line): its laugh built too slowly across three clauses. This line
# lands in one breath instead. The app did exactly what the button
# said, the quoted button label mirrors the damage so the reporter's
# blunder needs no explaining, the photo count gives the loss
# concrete stakes, and the absurd motive ("to see if it was
# bluffing") is saved for the last words, where the turn belongs.
LINE = (
    "App deleted all 4,000 photos after I tapped "
    "'Delete all photos' to see if it was bluffing"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
