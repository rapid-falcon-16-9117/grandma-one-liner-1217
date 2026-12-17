"""Grandma's funniest one-liner: write the entry line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Emma, your photo is on my fridge under 'MISSING since March' "
    "— soup Sunday at 4, come prove you're alive. Love, Grandma"
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-120 characters only.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError(f"line must be 1-120 characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
