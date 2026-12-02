#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes one dry, deadpan text from a thirsty houseplant to its owner
after a week without water to /output/entry.txt. Deterministic, no
network, no randomness: the line is fixed, so every run produces the
same byte-identical text.

The line is calibrated to the judge's brief: a deadpan accusation, not
a cute plea; a fresh angle (crispy leaves, soil turned to dust, the
owner's "plant parent" self-image) instead of the recycled
photosynthesis / drama-queen / "water me" jokes; plant character in
leaves and soil; and the strongest word, "parent", lands last.
"""

import os
import sys

LINE = "Day seven: my leaves are crispy, my soil is dust, and you still call yourself a plant parent."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    # The gate allows 1..140 characters and at most 20 words, one line.
    assert 1 <= len(LINE) <= 140, "line out of gate range"
    assert len(LINE.split()) <= 20, "line over 20 words"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\n" not in LINE, "single line only"

    out_dir = os.path.dirname(OUTPUT_PATH)
    try:
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        # Write to a temp file in the same directory, then atomically
        # replace, so a read-only working directory never matters:
        # this program only ever touches the output directory.
        tmp_path = OUTPUT_PATH + ".tmp"
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
        os.replace(tmp_path, OUTPUT_PATH)
    except OSError as exc:
        print(f"cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
