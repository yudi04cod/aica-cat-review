#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line -- the honest review a cat would give its human --
to /output/entry.txt. The line is a fixed, hand-written string: no
randomness, no network access, no input files, no secrets. The output is
therefore byte-identical on every run.

The line, in the cat's own voice:
    You feed me, then steal my warm laptop and call ME needy, so the
    3am zoomies are self-defense.

Why this line: it is a review of the human, not a joke about the cat.
It opens with the one thing the human gets right (the food service),
then turns on them -- the human steals the cat's warm laptop spot and
has the nerve to call the cat needy -- and lands the twist by
reframing the 3am zoomies as self-defense. One concrete feline detail
(the warm laptop) does the work, and the whole verdict fits in a
single tight sentence of 94 characters, well inside the 120-character
gate, with no can-opener or empty-bowl cliche in sight.
"""

import os

# The review, exactly as it must appear in /output/entry.txt.
REVIEW = (
    "You feed me, then steal my warm laptop and call ME needy, "
    "so the 3am zoomies are self-defense."
)

# Competition gate: 1 to 120 characters, not only whitespace.
MIN_LENGTH = 1
MAX_LENGTH = 120

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Refuse to write anything that would fail the competition gate."""
    if not isinstance(line, str):
        raise TypeError("review must be a string")
    if len(line) < MIN_LENGTH:
        raise ValueError("review is empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"review is {len(line)} characters, over the {MAX_LENGTH} limit"
        )
    if not line.strip():
        raise ValueError("review is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")


def main() -> None:
    validate(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)
    # Read the file back and confirm it holds exactly the validated line:
    # a stray newline or encoding surprise must fail loudly, not silently
    # ship a different text to the judge.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != REVIEW:
        raise ValueError("written file does not match the validated review")
    print(f"Wrote {len(REVIEW)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
