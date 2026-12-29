"""Strangers Build Log: Three Days, Two Strangers.

Writes the stamped three-day build log to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

DAY_ONE = (
    "STRANGERS BUILD LOG - Pocket Lantern Co., folding lantern "
    "kit, ships flat.\n"
    "DAY 1 [stamp KEY-EMBER] Took key, company, private address. "
    "next_job for Stranger One, exact: cut 12 panels, "
    "each 90x140mm; scores 2mm deep every 35mm; one 20mm round "
    "hole centred on panel 1 only; no glue, no print; folds flat "
    "to 90x35mm. In return, two parts for another project: "
    "hinge template, size chart.\n"
)

DAY_TWO = (
    "DAY 2 [stamp EMBER-RETURN] Same address, Stranger One's "
    "panels: 20mm hole centred, clean, but panels 4-6 scored "
    "every 30mm, not 35mm, so it leans. My mistake, put right: "
    "my job never said from which edge. Correction: measure "
    "every score from the left edge, recut panels 4-6 only. "
    "Next: Stranger Two assembles one, photographs it lit and "
    "folded, notes any tear.\n"
)

DAY_THREE = (
    "DAY 3 [stamp RETURN-LIT] Stranger Two's lantern stands "
    "straight, folds flat, no tears; recut fixed the lean. On "
    "sale today: Pocket Lantern kit, first run of 50. Two "
    "strangers, three days, one product, shipped.\n"
    "Piece 12 Code STRANGERS-12-LANTERN"
)

TEXT = DAY_ONE + DAY_TWO + DAY_THREE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
