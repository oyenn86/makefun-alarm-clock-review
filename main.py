"""Funniest One-Line Alarm Clock Review.

Writes one review line, at most 140 characters, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Revision: the first draft said "it glows", which could be any gadget.
Naming "my alarm clock" up front makes it unmistakably a review of
this clock, and dropping "just" tightens the snooze payoff. The line
names concrete details -- the bedside glow, the exact 6:30 wake time,
the snooze button -- and gives a five-star verdict for the very
behaviour that torments its owner: the praise and the complaint are
the same thing, and the payoff lands on the final word, "apology".
"""

import os
from pathlib import Path

LINE = (
    "Five stars: my alarm clock glows like a bedside lighthouse all "
    "night, then screams at 6:30; snooze is a nine-minute apology."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
