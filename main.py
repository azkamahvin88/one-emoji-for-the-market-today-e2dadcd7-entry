"""One Emoji for the Market Today.

One program, one job: write the single emoji that reads the market on
Saturday 5 December 2026. The pick is fixed text, chosen before the run
from the day's verified market facts, so the program is fully
deterministic: no clock, no randomness, no network, no input.

The pick is U+1FAA6 HEADSTONE. On 5 Dec 2026 Bitcoin flash-crashed to
$41,541 — down 30% in 45 hours, its lowest since January 2024 — and
$3.79 billion of leveraged positions were liquidated in 24 hours, 86%
of them longs. The headstone is the deadpan epitaph for those longs:
the funniest, sharpest, most today-only read on a market that buried
its bulls in five-minute candles.

The program writes the emoji to ``entry.txt`` inside the output
directory the sandbox provides (``MAKEFUN_OUTPUT_DIR``, ``/output`` in
the grader), which is the file the gate scorer reads.
"""

import os
import sys

EMOJI = "\U0001faa6"  # 🪦 HEADSTONE — RIP longs, 5 Dec 2026

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_entry() -> str:
    """Return the entry: exactly one emoji, nothing else.

    The gate scorer only judges a text of 1 to 280 characters, and the
    judge only accepts a single emoji with no words or other characters,
    so anything outside that is refused here instead of emitted: a
    program that can only ever write a valid entry cannot fail the gate
    by accident.
    """
    entry = EMOJI
    if len(entry) != 1 or not entry.strip():
        raise ValueError(f"entry must be exactly one emoji, got {entry!r}")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    return entry


def main(argv=None) -> None:
    entry = build_entry()
    if argv and "--validate" in argv:
        print(f"valid: {entry!r} ({len(entry.encode('utf-8'))} bytes, "
              f"{len(entry)} character)")
        return
    print(entry)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)
    # Verify what landed on disk is exactly the entry: one emoji, no
    # trailing newline, no extra bytes. A silent write failure must be
    # loud here, not a gate failure on the grader's side.
    with open(ENTRY_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != entry:
        raise ValueError(f"entry.txt mismatch: wrote {written!r}")


if __name__ == "__main__":
    main(sys.argv[1:])
