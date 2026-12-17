# SPDX-License-Identifier: MIT
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one original funny line -- the text message a houseplant sends
its owner after a week without water -- to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt`` when OUTPUT_DIR is set, for local tests).

The joke: a week of neglect has not merely wilted the plant, it has
reclassified it. Dry enough to be kindling, and emotionally marked
by the abandonment that got it there. Setup states the week plainly,
the punchline lands on the final phrase, and the whole line reads
in one breath like a real text.
"""

import os
from pathlib import Path

ENTRY = (
    "One week without water and I'm not a houseplant anymore "
    "\u2014 I'm kindling with abandonment issues."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space,
    # and a single line as the task asks.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
