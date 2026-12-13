#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt.

Entry for the make.fun bounty "One Line: The Funniest Excuse for
Being Late". The gate requires UTF-8 text of 1 to 200 characters,
not only white space. The line is written exactly, with no trailing
newline, so the judged text is precisely the joke and nothing else.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I rehearsed this apology in the mirror "
    "for 40 minutes, and my reflection kept asking follow-up questions."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line against the gate, then write it exactly."""
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    assert "\n" not in LINE, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(LINE.encode("utf-8"))

    # Read back and confirm the file holds exactly the line: same
    # bytes, no trailing newline, valid UTF-8 within the gate.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    assert written == LINE.encode("utf-8"), "written bytes differ"
    assert not written.endswith(b"\n"), "no trailing newline allowed"
    assert 1 <= len(written.decode("utf-8")) <= 200, "gate length"


if __name__ == "__main__":
    main()
