#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes the final one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), with no trailing newline.
Deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = "Thank you for clicking so precisely. No human clicks that precisely. Please click again, but worse."

MAX_CHARS = 200


def validate_entry(text: str) -> bytes:
    """Validate the one-liner before anything is written.

    Rules: 1-200 characters, a single line, non-blank, UTF-8 encodable.
    Returns the exact bytes to write. Raises SystemExit on any violation
    instead of silently writing a broken entry.
    """
    if not text or not text.strip():
        raise SystemExit("error: entry is empty or blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"error: entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("error: entry must be a single line")
    try:
        return text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"error: entry is not UTF-8 encodable: {exc}") from exc


def main() -> None:
    payload = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(payload)
    # Verify what actually landed on disk matches what was validated.
    with open(path, "rb") as f:
        written = f.read()
    if written != payload:
        raise SystemExit(
            f"error: wrote {len(written)} bytes but expected {len(payload)}; "
            "output file does not match the validated entry"
        )


if __name__ == "__main__":
    main()
