#!/usr/bin/env python3
"""Write one single-sentence excuse for being late to entry.txt.

Craft notes
-----------
- One mechanism, one scene: busker Leo borrows the narrator's umbrella
  in a downpour, so the cause of the delay (waiting, umbrella-less, in
  the rain) is the same event as the punchline (being charged for it).
- A named person holds a literal artifact throughout, and the
  consequence happens on-page in front of a witnessed crowd: Leo passes
  his hat round, then charges the narrator to get the umbrella back.
- The line opens plausibly and sayably ("Sorry — ..."), escalates in
  verbs in motion (borrowed / passed / handed back / charging), and
  ends on the exact money figure, which is the final beat.
- No traffic, alarm clock, dog, or satnav cliches; the humour is
  good-natured and pokes at the situation, not at any group.
- The sentence uses most of the 160-character budget without padding:
  every clause either explains why the narrator could not leave or
  sets up the charge at the end.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Sorry — busker Leo borrowed my umbrella in the downpour as a prop, "
    "passed his hat round the crowd it gathered, and handed it back "
    "only after charging me $5."
)


def validate(line: str) -> None:
    """Raise ValueError unless line is a single sentence within budget."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if len(line) > 160:
        raise ValueError(f"line is {len(line)} characters; limit is 160")
    if not line.endswith("."):
        raise ValueError("line must end with a full stop")
    # Single sentence: no sentence-ending punctuation before the final dot.
    body = line[:-1]
    for mark in (".", "!", "?"):
        if mark in body:
            raise ValueError("line must be a single sentence")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    os.chmod(entry, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
