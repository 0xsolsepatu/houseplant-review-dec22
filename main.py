#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review: one line."""

import os
from pathlib import Path

REVIEW = (
    "Performance review: waters me like a quarterly deadline, "
    "talks to me only when guests visit, and still calls my one "
    "new leaf 'our growth' - exceeds expectations, barely."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
