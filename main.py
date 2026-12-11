#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
to be as funny and as painful as possible.

The line is built in three beats: an ironic corporate reassurance
("for your own safety"), the casualty (the unsaved work), and the
punchline on the final word ("stranger") — the system no longer
knows you. No trailing newline: the gate counts every character.
"""

import os

LINE = (
    "Your session expired for your own safety. "
    "Your unsaved work wasn't so lucky. "
    "Please log in again and start over, stranger."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    # The grader mounts its output dir at /output and also exports it
    # as MAKEFUN_OUTPUT_DIR; prefer the variable when it is set so the
    # file lands in the scored artifact dir in either layout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
