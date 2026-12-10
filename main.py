# SPDX-License-Identifier: MIT
"""Write one printer excuse line to entry.txt (make.fun program/v1)."""

import os
from pathlib import Path

LINE = (
    "Great \u2014 it printed a perfect test page just to prove it could, "
    "then quit on the one due in five minutes."
)


def check(text: str) -> bool:
    """Gate: UTF-8 text of 1-160 characters, not only whitespace, one line."""
    return (
        1 <= len(text) <= 160
        and bool(text.strip())
        and "\n" not in text
        and "\r" not in text
    )


def main() -> None:
    if not check(LINE):
        raise ValueError("entry line fails the 1-160 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
