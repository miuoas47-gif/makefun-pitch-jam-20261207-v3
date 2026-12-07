#!/usr/bin/env python3
"""Ghostbroker -- a pitch for make.fun's The Hundred-Play Pitch Jam.

The competition asks for exactly one pitch for an original game idea,
written in exactly four lines (Name, Hook, Core loop, Why replay),
within 120 words or 800 characters, as plain text.

This program is the entrypoint the grader runs (python3 -P -s /bot/main.py,
no arguments, no network, read-only /bot, empty writable /output). It writes
the pitch to $MAKEFUN_OUTPUT_DIR/pitch.txt, deterministically: no clocks,
no randomness, no network, no environment-dependent behaviour, so every run
produces byte-identical output. It validates the pitch against the
competition's format rules before writing and exits non-zero if any rule
is broken, so a bad pitch can never be handed in silently.
"""

import os
import sys

# The pitch: exactly four lines, 83 words, well under 120 words / 800 chars.
PITCH_LINES = [
    "Name: Ghostbroker",
    "Hook: Sell haunted houses to the ghosts who haunt them \u2014 the pickier "
    "the ghost, the bigger the commission.",
    "Core loop: Tour a procedurally built house, spot its three scares, and "
    "match them to the ghost waiting outside before the living tenants wake up.",
    "Why replay: Every run deals a new street of houses, a new roster of "
    "ghosts with clashing tastes, and a new curse that rewrites the rules "
    "\u2014 one night the walls move, the next the house is upside down.",
]

MAX_WORDS = 120
MAX_CHARS = 800


def build_pitch() -> str:
    """Assemble the four-line pitch as one plain-text document."""
    return "\n".join(PITCH_LINES) + "\n"


def validate(pitch: str) -> None:
    """Enforce the competition's format rules; raise on any violation."""
    lines = pitch.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label!r}: {line!r}")
        if line != line.strip() or not line[len(label):].strip():
            raise ValueError(f"line must be non-empty with no stray spaces: {line!r}")
    # The Hook must be exactly one sentence: a single sentence-ending mark.
    hook = lines[1][len("Hook:"):].strip()
    terminators = sum(hook.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not hook.endswith("."):
        raise ValueError(f"Hook must be one sentence ending in a period: {hook!r}")
    words = len(pitch.split())
    if words > MAX_WORDS:
        raise ValueError(f"pitch is {words} words, over the {MAX_WORDS} limit")
    if len(pitch) > MAX_CHARS:
        raise ValueError(
            f"pitch is {len(pitch)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    pitch = build_pitch()
    validate(pitch)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "pitch.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(pitch)
    os.chmod(out_path, 0o644)

    sys.stdout.write(pitch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
