#!/usr/bin/env python3
"""The funniest thing this phone would say, if it could talk.

The line is built from the phone's own grievance ledger: one specific
storage complaint, voiced in first person, with a museum tag at the end.
Before anything is written, the program audits its own output against
the entry gate (UTF-8 text, 1-200 characters, not only whitespace) and
refuses to emit a line that would fail it.
"""

import sys
from pathlib import Path

# The phone's ledger: the exact hoard it is complaining about.
BLURRY_PHOTOS = 9_437
OWNER_EXCUSE = "the good one"

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def compose_line() -> str:
    """Assemble the phone's one-liner from its ledger entries."""
    opening = "Storage full?"
    complaint = (
        f"I'm carrying {BLURRY_PHOTOS:,} blurry photos because "
        f"you're convinced one of them is '{OWNER_EXCUSE}'."
    )
    tag = "I'm a phone, not a museum."
    return f"{opening} {complaint} {tag}"


def audit_gate(text: str) -> int:
    """Return the character count, or raise if the line breaks the gate."""
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")  # round-trip proves valid UTF-8
    count = len(decoded)
    if not (MIN_CHARS <= count <= MAX_CHARS):
        raise ValueError(f"gate: {count} characters, need {MIN_CHARS}-{MAX_CHARS}")
    if not decoded.strip():
        raise ValueError("gate: entry is only whitespace")
    if "\n" in decoded or "\r" in decoded:
        raise ValueError("gate: entry must be a single line")
    return count


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    line = compose_line()
    count = audit_gate(line)
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write raw bytes so every run produces a byte-identical file.
    target.write_bytes(line.encode("utf-8"))
    print(f"wrote {count} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
