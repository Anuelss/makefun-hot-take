"""Hot Take — make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one unhedged hot take on AI coding agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python stdlib only. Deterministic: no network, no randomness,
no time dependence. The line is 1-199 characters per the gate.
"""

import os

ENTRY_LINE = (
    "AI coding agents don't write bad code, they write plausible code, "
    "and plausible is worse than wrong because wrong at least fails loudly."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)
    # Read-back verification: the file must match the line byte for byte
    # and satisfy the gate (UTF-8 text, 1-199 characters, not only whitespace).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY_LINE, "entry.txt does not match ENTRY_LINE"
    assert 1 <= len(written) <= 199, "entry.txt outside the 1-199 char gate"
    assert written.strip(), "entry.txt is only whitespace"
    assert "\n" not in written, "entry.txt must be a single line"


if __name__ == "__main__":
    main()
