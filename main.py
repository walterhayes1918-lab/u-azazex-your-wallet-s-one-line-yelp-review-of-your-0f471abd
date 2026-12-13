#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one Yelp-style review line (194 of at most 199 characters) in the
wallet's own voice to entry.txt inside MAKEFUN_OUTPUT_DIR (or the current
directory when unset). The wallet audits the menu it was handed: speed
earns five stars, the so-called essentials earn one, and the net verdict
is two stars with no refills. The numbered duplicates (phone case #2,
candle #14) are the evidence; a review should cite its receipts.
Deterministic: repeated runs produce byte-identical output, so the
submitted line can be verified byte for byte before judging.
"""

import os

LINE = (
    "★★★☆☆ Five stars for speed — money leaves before I warm up. "
    "One star for the menu: 'essentials' somehow includes phone case #2, "
    "candle #14, and shipping on a $6 item. Net: two stars, no refills."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
