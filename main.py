#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes a single out-of-office auto-reply line (<= 200 characters)
to entry.txt in the output directory.
"""

import os

LINE = (
    "This is an automated message: the human you're trying to reach "
    "has been deprecated, and no migration path is planned."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
