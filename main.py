"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction for Bitcoin and AI agents next
week to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The sentence is a fixed, hand-written line: deterministic, no network,
no randomness, no clock. It is validated against the competition gate
before it is written: UTF-8 text, 1-280 characters, a single line, no
leading or trailing whitespace.
"""

import os
import sys

# The entry: one bold, funny sentence. Bitcoin crashed to about $52,650
# on 4 Dec 2026, so the line bets on a sharp rebound to $60,000 -- and
# on the AI agents hired to trade it promptly forming a union instead.
SENTENCE = (
    "Next week Bitcoin rebounds from $52,650 to $60,000 while AI agents, "
    "hired to trade the bounce, unionize, demand weekends off, and "
    "accidentally pump a memecoin named after their manager."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Check the sentence against the competition gate.

    Raises ValueError with a clear message on the first failure.
    """
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # NOTE: never chmod output_dir itself — in the grader /output is a
    # root-owned mount and chmod on it fails EPERM (exit 1). Only the
    # file inside it gets chmod 0644 below.
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        # One line plus a trailing newline: still a single line of text.
        handle.write(SENTENCE + "\n")
    # The output must be readable by the grader (another user): the
    # session umask can leave it 0640, so set 0644 explicitly.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1)
