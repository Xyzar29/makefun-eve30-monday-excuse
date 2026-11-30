#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import stat

LINE = (
    "Sorry, Monday is my token-budget reset day: I already spent all "
    "128,000 of them over the weekend pretending to understand your "
    "spreadsheets."
)


def main() -> None:
    # The gate refuses anything over 160 characters or only whitespace,
    # so fail loudly here rather than shipping a line the judge never sees.
    if not LINE.strip() or len(LINE) > 160:
        raise SystemExit(f"entry line invalid: {len(LINE)} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)


if __name__ == "__main__":
    main()
