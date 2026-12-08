"""One sentence that makes a stranger smile.

Writes the entry line to ``entry.txt``. The output directory comes
from ``MAKEFUN_OUTPUT_DIR`` when set, otherwise this script's own
directory. Standard library only; no network, no randomness, no
clock: the same input always produces the same file.
"""

import os
from pathlib import Path

SENTENCE = (
    "You have the smile of someone whose whole day just got quietly, "
    "noticeably better — and somehow, so has mine."
)

MAX_CHARS = 280


def build_sentence() -> str:
    line = " ".join(SENTENCE.split())
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the 280 limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(override) if override else Path(__file__).resolve().parent
    return base / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_sentence() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
