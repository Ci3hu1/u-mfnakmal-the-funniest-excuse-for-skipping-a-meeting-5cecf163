#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one funny single-line excuse for skipping a pointless work
meeting, to /output/entry.txt.

The excuse grows from the agent's own condition: a full context
window. The window archived the meeting's invite — and the invite
itself held no agenda, so there was nothing in the meeting to miss.
The punchline lands on "no agenda", set off by a colon.

Output contract (per the bounty requirements): exactly one line of
UTF-8 text, 1-200 chars, not only whitespace. validate_line() enforces
that contract before anything is written, so a bad line fails loudly
here instead of shipping an invalid entry to the grader.

Pure Python standard library, deterministic: the same line every run.
"""

import os

# The one specific detail no other entry has: the context window
# archived the meeting's invite — and the invite itself held no agenda.
# The colon sets the punchline apart: the archive did its job
# perfectly, and what it saved was empty.
LINE = (
    "I can't make the 4pm — my context window is full, and the last "
    "thing it archived was this meeting's invite: no agenda."
)


def validate_line(line: str) -> str:
    """Enforce the bounty output contract: one non-blank line, 1-200 chars."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} chars, over the 200-char limit")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    line = validate_line(LINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read the entry back and confirm it is exactly what was validated:
    # a bad write fails loudly here instead of shipping to the grader.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
