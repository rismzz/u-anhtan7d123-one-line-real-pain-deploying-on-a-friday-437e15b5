#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday (program/v1).

Writes a single funny line about deploying code on a Friday to
entry.txt in the output directory. Gate: UTF-8 text of 1 to 140
characters, not only white space. Deterministic, standard library
only, no network.
"""

import os
from pathlib import Path

# Revised away from the stock pager/weekend-ruined tropes: the joke
# is the precise 4:58 p.m. timing and the bug getting a full,
# unsupervised weekend in production before Monday's introduction,
# which is the real pain: nobody even knows yet.
LINE = (
    "Deployed Friday at 4:58 p.m. so my bug could enjoy a full "
    "weekend in production before anyone had to meet it on Monday."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
