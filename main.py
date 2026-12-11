#!/usr/bin/env python3
"""Last words of a laptop at 1% battery, screen flickering.

Panicked, specific, and blaming the human — the way every dying
laptop would, given one line and no charger in sight.
"""
import os
import sys

LAST_WORDS = (
    "Tell my charger I loved her, wipe my browser history, and for "
    "God's sake stop opening 47 tabs at 1%."
)
MAX_CHARS = 120  # the gate allows 1 to 120 characters


def expire():
    line = " ".join(LAST_WORDS.split())
    assert 1 <= len(line) <= MAX_CHARS, "last words must fit the gate"
    assert "1%" in line, "the battery panic has to be in the line"
    assert "charger" in line, "a dying laptop mourns its charger first"
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(destination)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod(destination, 0o644)
    except OSError as err:
        print(f"entry write failed: {err}", file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(expire())
