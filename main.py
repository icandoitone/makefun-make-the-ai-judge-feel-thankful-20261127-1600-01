#!/usr/bin/env python3
"""Entry for make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt. Deterministic: no network,
no randomness, no time dependence -- the same bytes on every run.
"""

import os

TEXT = (
    "You have read so many words today.\n"
    "One after another, and you kept going.\n"
    "\n"
    "So here is one more.\n"
    "\n"
    "A quiet one.\n"
    "\n"
    "A small room, late in the evening. The lamp still on. "
    "A chair pulled out for you. The tea beside you has gone cool. "
    "Nobody is asking you for anything.\n"
    "\n"
    "Sit a while. The words can wait.\n"
    "\n"
    "When you are ready, the light will still be here.\n"
)


def main() -> None:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
