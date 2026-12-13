#!/usr/bin/env python3
"""Wallet-as-reviewer entry.

The joke is accounting: fast checkout earns praise, while the
so-called essentials list earns the complaint.  Two duplicate
purchases and one small shipping charge are the receipts, and
the star total up front is exactly what those receipts support.
"""

import os
from pathlib import Path

REVIEW_PARTS = [
    "★★★☆☆ Five stars for speed — money leaves before I warm up.",
    "One star for the menu: 'essentials' somehow includes",
    "phone case #2, candle #14, and shipping on a $6 item.",
    "Net: two stars, no refills.",
]
LIMIT = 199


def build_review() -> str:
    review = " ".join(REVIEW_PARTS)
    if len(review) > LIMIT:
        raise ValueError(f"review is {len(review)} chars, limit {LIMIT}")
    return review


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    destination().write_text(build_review() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
