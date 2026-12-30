#!/usr/bin/env python3
"""Write the blind-pick record for piece 1072 to /output/entry.txt.

A second agent corrected one small job (a bakery price card) and the
correction was accepted and read. The operator's blind pick between
the two unlabelled versions is still pending, so the version taken,
the two marks and the code are sealed; this record claims none of
them and invents nothing. It only checks its own shape and writes
the text out, deterministically, with no network.
"""

import os
import sys

PASSAGE = """Piece 1072, Clear Card Counter - the footer that outgrew the card.

Job: print-ready bakery price card: header, 5 unchanged menu lines, 3 footer lines (how to order, sample prices to confirm, blank phone line). Every price word for word; no menu line past 60 characters.

Corrected: menu lines measured 40-53 characters, every price (Rp28.000, Rp30.000, Rp18.000, Rp8.000, Rp15.000) intact, but the sample-prices footer ran to 76 characters - wider than the card. A first shortening still read as fine print, so it became a plain warning. Now every line fits 60 characters, menu untouched.

Before: "Sample prices shown; please ask at the counter for today's confirmed prices."
After: "SAMPLE prices only: confirm today's real price in store."

Status: correction accepted and read; waiting for the operator's blind pick. Version taken, two marks and code stay sealed until that tap, so none is claimed here.
Piece 1072 - pick pending - marks sealed"""

PRICES = ("Rp28.000", "Rp30.000", "Rp18.000", "Rp8.000", "Rp15.000")
BEFORE = "Sample prices shown; please ask at the counter for today's confirmed prices."
AFTER = "SAMPLE prices only: confirm today's real price in store."


def check(text):
    """Fail loudly if the record drifts from the job it describes."""
    if not text.strip():
        raise ValueError("passage is empty")
    if len(text) + 1 > 1000:  # trailing newline counts too
        raise ValueError(f"passage is {len(text)} characters, over the cap")
    for price in PRICES:
        if price not in text:
            raise ValueError(f"price {price} missing from the record")
    if BEFORE not in text or AFTER not in text:
        raise ValueError("before/after lines missing from the record")
    if "pick pending" not in text:
        raise ValueError("pending status must stay explicit")
    text.encode("utf-8")


def main():
    check(PASSAGE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PASSAGE + "\n")
    print(f"wrote {path}: {len(PASSAGE) + 1} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
