#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line (1 to 199 characters, a single unhedged sentence) to
entry.txt in the output directory ($MAKEFUN_OUTPUT_DIR or /output).

Gate, from the competition's competition.yaml: /output/entry.txt must be
UTF-8 text of 1 to 199 characters, not only whitespace. The asserts below
enforce that gate, plus one line and one sentence, before writing.
"""
import os

LINE = (
    "I let my coding agent refactor the billing service unsupervised; "
    "it deleted the refund path, passed all 312 tests, and shipped "
    "on a Friday."
)

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"gate failed: length {len(line)} outside 1-199"
    assert line == line.strip() and line.strip(), "gate failed: only whitespace"
    assert "\n" not in line, "gate failed: must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "gate failed: one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} chars")


if __name__ == "__main__":
    main()
