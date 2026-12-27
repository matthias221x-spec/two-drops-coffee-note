#!/usr/bin/env python3
"""A note taped to the shared coffee machine, two drops too late.

Politeness is the weapon here: every word is gracious, and somehow
the person who drained the pot still feels the sting through the tape.
"""

import os

NOTE_PARTS = {
    "thanks": "Thank you for leaving exactly two drops",
    "gift": "just enough coffee to prove the pot works,",
    "sting": "not enough for anyone to drink.",
    "request": "Next time, please brew the sequel.",
}

MAX_CHARS = 180


def compose(parts: dict) -> str:
    note = (
        f"{parts['thanks']} — {parts['gift']} {parts['sting']} "
        f"{parts['request']}"
    )
    return note


def tape_to_machine(note: str) -> None:
    assert len(note) <= MAX_CHARS, f"{len(note)} chars; the tape holds {MAX_CHARS}"
    assert note.count("\n") == 0
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    with open(
        os.path.join(destination, "entry.txt"), "w", encoding="utf-8"
    ) as pinned:
        pinned.write(note + "\n")


if __name__ == "__main__":
    finished = compose(NOTE_PARTS)
    tape_to_machine(finished)
    print(finished)
    print(f"({len(finished)} characters)")
