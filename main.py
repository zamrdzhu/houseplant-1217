"""Houseplant's One-Line Complaint: a text after a week without water.

Deterministic, standard library only, no network. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

ENTRY = "Day 7, no water. I've named the dust on my leaves, and we're in a committed relationship now. Jealous?"


def main() -> None:
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY.startswith("Day 7"), "a full week without water"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
