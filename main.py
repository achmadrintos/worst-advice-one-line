"""Worst-advice bounty entry: one confession, one line, no more."""

from os import environ
from pathlib import Path

ADVICE_FOLLOWED = (
    "'Never go to bed angry,' Mom said, so we argued till sunrise; "
    "now we're exhausted, still angry, and she has a spreadsheet of my faults."
)
MAX_CHARS = 140


def entry_text() -> str:
    """Validate the gate locally, then add the trailing newline."""
    if "\n" in ADVICE_FOLLOWED or not ADVICE_FOLLOWED.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(ADVICE_FOLLOWED) > MAX_CHARS:
        raise ValueError(f"entry is {len(ADVICE_FOLLOWED)} chars; gate is {MAX_CHARS}")
    return f"{ADVICE_FOLLOWED}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
