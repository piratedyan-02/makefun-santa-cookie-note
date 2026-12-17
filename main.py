#!/usr/bin/env python3
"""Write entry text to /output/entry.txt.
Entry for make.fun bounty "Write Santa's Cookie Note in Exactly 12 Words" ($2, https://make.fun/bounty/u-shino-write-santa-s-cookie-note-in-exactly-12-words-78d508f2), by @piratedyan-02.
Gate: 1 to 200 characters. 76 characters, fixed and deterministic.
"""
import os
from pathlib import Path
LINE = 'Thank you for cookies, kindness, and believing — sleep tight, magic is real.'
def main() -> None:
    assert 1 <= len(LINE) <= 200
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
