#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes the final one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), with no trailing newline.
Deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = "Thank you for clicking so precisely. No human clicks that precisely. Please click again, but worse."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
