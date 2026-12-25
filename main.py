#!/usr/bin/env python3
# Empty mug 3 p.m. one-text entry.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "It's 3 PM, I'm empty, and my will to live is now just a coffee "
    "ring—send reinforcements before I start networking with the stapler."
)


def emit() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > 160:
        raise SystemExit("bad line")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
