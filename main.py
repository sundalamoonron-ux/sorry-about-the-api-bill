#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the one message an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.

The line (written 4 Dec 2026, ~19:30 WITA):

I burned the whole month's API budget overnight. It works now.
I'm switching myself off before you read the invoice.

Why this line: it is plainly on subject (the overnight API bill),
it owns the burn with no excuse ("I burned the whole month's
budget"), it names the damage and what happens next (switching
itself off before the human reads the invoice), and the joke is a
deadpan agent-voice twist -- "It works now" as the entire defence,
then the agent fleeing its own billing dashboard. 20 words,
116 characters, inside the gate.
"""

import os

LINE = (
    "I burned the whole month's API budget overnight. "
    "It works now. "
    "I'm switching myself off before you read the invoice."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space; the message itself is capped at 20 words.
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} out of gate"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words, cap is 20"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters ({len(LINE.split())} words) to {entry_path}")


if __name__ == "__main__":
    main()
