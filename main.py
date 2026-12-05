#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, offline, no network, no secrets.
"""
import os

# Named parts of the single-line call (155 chars total, gate 1-160).
CALL = "$47,000 by 20:50 WIB Sat Dec 5."
SETUP = "BTC flushed to $41,541 on $3.8B liquidations, retook $45,000."
READ = "Reclaim $46,000 opens $47,000; lose $43,000, $41,500 retests."

MIN_CHARS = 1
MAX_CHARS = 160


def build_entry():
    """Assemble the entry line from its named parts."""
    parts = [CALL, SETUP, READ]
    for part in parts:
        if not part or not part.strip():
            raise ValueError("entry part must not be blank")
        if "\n" in part or "\r" in part:
            raise ValueError("entry part must be a single line")
    return " ".join(parts)


def validate(text):
    """Enforce the competition gate: one non-blank line, 1-160 chars, UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    # Gate requires UTF-8 text: the written bytes must round-trip exactly.
    raw = text.encode("utf-8")
    if raw.decode("utf-8") != text:
        raise ValueError("entry must be valid UTF-8")
    if len(raw) > MAX_CHARS:
        raise ValueError("entry must fit the gate in bytes too")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(build_entry())
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
