#!/usr/bin/env python3
"""Friday Deploy Regret - one original line about the real pain of a Friday deploy.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
checks the competition gate (a single line of 1-140 characters) and prints it.
"""

import os
from pathlib import Path

LINE = (
    "I deployed on Friday, so my weekend now has an on-call rota, "
    "an incident channel, and a status page with my name on it."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing space"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out_dir / 'entry.txt'})")


if __name__ == "__main__":
    main()
