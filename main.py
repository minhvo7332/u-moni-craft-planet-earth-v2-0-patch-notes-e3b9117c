#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - entry program.

Writes one single-line patch note for Planet Earth v2.0 to
/output/entry.txt. Deterministic: no clock, no randomness, no network,
no input files, no model calls. The note is a fixed string chosen at
build time; the program only validates it against the gate and writes it.
"""

import os

# The entry: one line, 1-180 characters, UTF-8, not only whitespace.
# The change: rain is rescheduled to Tuesdays only. Who feels it: all
# 8 billion users, who still get wet on Mondays - the fix ships, the
# known issue stays. Straight changelog voice, no explanation.
ENTRY = (
    "Fixed: rain now ships on Tuesdays only; "
    "8 billion users still get wet on Mondays (known issue)."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit("entry must be 1-180 characters, got %d" % len(text))
    if not text:
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
