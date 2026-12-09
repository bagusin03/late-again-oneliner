#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entry writer.

Writes a single 121-character excuse for arriving late to /output/entry.txt.
Offline and deterministic: stdlib only, no network, no clock, no randomness.
"""

from pathlib import Path

ENTRY = "Sorry I'm late \u2014 the elevator stopped on every floor, and by floor nine we'd formed a committee and elected me treasurer."
OUTPUT = Path("/output/entry.txt")

# Competition cap from RULES.txt: the gate requires /output/entry.txt to be
# UTF-8 text of 1 to 140 characters, a single line, not only whitespace.
MAX_CHARS = 140


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    print(str(OUTPUT))


if __name__ == "__main__":
    main()
