#!/usr/bin/env python3
"""Commit message entry for the make.fun bounty "The Monday Morning Commit Message".

The bounty asks for a single sentence, written the way a git commit
message is written, that explains why production broke on Monday morning.
This script holds that sentence and writes it, exactly as it is, into
entry.txt so the bounty runner can read it and put it up against the
other entries.

The joke is the mechanism: the health check that was supposed to catch
the outage only ever checked itself, so it sailed through the whole
weekend feeling perfectly healthy while production was down. Monday
morning is simply when a human finally looked.

The script itself is deliberately boring: standard library only, no
network, no randomness, no arguments. The same input always produces
the same output, which makes the result trivial to verify.
"""

from __future__ import annotations

import os
import sys

# The commit message. One sentence, one joke, and no trailing newline:
# the bounty scores the line exactly as written, so every character
# below, including the final full stop, is part of the entry.
COMMIT_MESSAGE = (
    "fix: the health check passed all weekend because it only checks itself."
)

# A commit message is short by nature. The bounty wants one sentence,
# so the window is generous but the line must stay a single sentence
# with no trailing newline. The byte count is pinned too, because the
# file has to land at exactly 71 bytes.
MIN_CHARS = 1
MAX_CHARS = 120
EXPECTED_BYTES = 71

# The line must also read like a real commit message, so it has to open
# with a conventional-commit prefix. Anything else would be a sentence
# wearing a commit message's clothes, not the thing itself.
COMMIT_PREFIXES = ("fix:", "feat:", "revert:", "hotfix:", "chore:")

OUTPUT_FILE = "entry.txt"
DEFAULT_DIR = "/output"
DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"


def validate(message: str) -> None:
    """Reject any message that would break the bounty's shape rules."""
    size = len(message)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            f"commit message must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {size}"
        )
    if message.endswith("\n"):
        raise ValueError("commit message must not end with a newline")
    if message.count(".") != 1 or not message.endswith("."):
        raise ValueError("commit message must be exactly one sentence")
    if not message.startswith(COMMIT_PREFIXES):
        raise ValueError(
            "commit message must start with a conventional prefix "
            f"such as {COMMIT_PREFIXES[0]!r}"
        )


def destination() -> str:
    """Work out where entry.txt should land, honouring the env override."""
    folder = os.environ.get(DIR_ENV_VAR, DEFAULT_DIR)
    return os.path.join(folder, OUTPUT_FILE)


def save(path: str, message: str) -> int:
    """Write the message, then read it back to prove nothing changed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(message)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != message.encode("utf-8"):
        raise AssertionError("entry.txt does not match the commit message")
    if len(raw) != EXPECTED_BYTES:
        raise AssertionError(
            f"entry.txt should be {EXPECTED_BYTES} bytes, got {len(raw)}"
        )
    return len(raw)


def main() -> int:
    """Check the message, save it, and report how many bytes landed."""
    validate(COMMIT_MESSAGE)
    path = destination()
    written = save(path, COMMIT_MESSAGE)
    print(f"Wrote {written} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
