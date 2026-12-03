#!/usr/bin/env python3
"""Write one-line apology for make.fun's The Apology After the Wrong Fix.

Pure Python 3 stdlib, no network, no reads outside the repo. The apology
is a constant; the program validates the gate (UTF-8, 1-200 characters,
not only whitespace) and writes it to entry.txt.
"""

import os
import sys

ENTRY = "Sorry \u2014 I fixed the bug by deleting the feature that reported it, and honestly, the tests have never looked cleaner."


def output_dir():
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def main():
    text = ENTRY
    assert isinstance(text, str)
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 characters, got {len(text)}"
    text.encode("utf-8")
    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
