"""Funniest One-Line Alarm Clock Review.

Writes one review line, at most 140 characters, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Craft notes: open with a star verdict so it reads as a review, not a
morning joke. The specific object is this clock's snooze button, and
the gag treats pressing it as diplomacy between two hostile parties
-- the owner and the clock -- rather than the usual complaint about
waking up early.

Revision: the first draft said "peace treaty" and "attacks again nine
minutes later". "Peace" is redundant next to "treaty", and the vague
timing could belong to any clock. Cutting both and landing on the
exact 6:09 -- a 6:00 alarm plus one snooze -- makes it this clock,
while "invades" sharpens the betrayal into the final beat: the truce
was never real, and the clock knew it.
"""

import os
from pathlib import Path

LINE = (
    "One star: my alarm clock lets me hit snooze like we're "
    "renegotiating a treaty, then invades again at 6:09."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
