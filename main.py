#!/usr/bin/env python3
"""The One Percent Excuse — the funniest one-line excuse a laptop gives
for dying at one percent battery.

The laptop speaks for itself: it spent its last percent keeping the
user's forty-seven tabs warm, and it is leaving with a polite,
passive-aggressive goodbye. One line, one breath, no charger gag,
no save-your-work gag, no update gag.
"""

import os
from pathlib import Path

# Gate: /output/entry.txt, UTF-8, one line, 1-200 characters.
MIN_LEN = 1
MAX_LEN = 200


def laptop_line() -> str:
    """The excuse, in the laptop's own voice."""
    return (
        "I spent my last one percent keeping your forty-seven tabs warm. "
        "You're welcome. Goodbye."
    )


def validate_line(line: str) -> str:
    """Enforce the gate: a single non-empty line within the length cap."""
    text = line.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def resolve_outdir() -> Path:
    """Grader output dir, or MAKEFUN_OUTPUT_DIR when run locally."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(outdir: Path, line: str) -> Path:
    """Write the validated line; the grader reads it as a different user."""
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / "entry.txt"
    path.write_text(line + "\n", encoding="utf-8")
    path.chmod(0o644)
    return path


def main() -> None:
    write_entry(resolve_outdir(), validate_line(laptop_line()))


if __name__ == "__main__":
    main()
