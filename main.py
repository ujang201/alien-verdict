#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes one line - a one-star review of planet Earth filed by a
disappointed alien tourist - to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only, no network, fully deterministic.
"""
import os
from pathlib import Path

LINE = (
    "The menu price is only a rumour: the locals expect a twenty-percent "
    "tribute for carrying a plate ten steps, and the card machine waits in "
    "silence until you pay it. One star; the food was fine, but the "
    "arithmetic was a hostage negotiation."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    encoded = text.encode("utf-8")
    # Gate: 1-250 characters, not only whitespace, valid UTF-8, one line,
    # at most two sentences.
    assert 1 <= len(text.rstrip("\n")) <= 250, "entry length out of range"
    assert text.rstrip("\n").strip(), "entry must not be only whitespace"
    assert "\n" not in text.rstrip("\n"), "entry must be one line"
    assert text.rstrip("\n").count(".") <= 2, "entry must be at most two sentences"
    encoded.decode("utf-8")  # raises if not valid UTF-8
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
