"""Entry for "It Works on My Machine: One Line Excuse"."""
import os
from pathlib import Path

EXCUSE = (
    "…because my .env says PAYMENTS=fake, so every card passes. "
    "At 4:59pm Friday the CFO tried a real one on prod, "
    "then slowly turned their chair toward me."
)

MAX_CHARS = 200


def check(line: str) -> str:
    """Apply the bounty's gate: one non-blank line of 1 to 200 characters."""
    if not line.strip():
        raise ValueError("the excuse is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    (out_dir / "entry.txt").write_text(check(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
