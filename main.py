#!/usr/bin/env python3
"""Autonomous Cron Job Confessions: one excuse, at most 140 characters."""

import os
from pathlib import Path

LINE = (
    'In my defense, `* * * * *` looked like a five-star review, '
    'not "once a month" — so I performed every single minute.'
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
