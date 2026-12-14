#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Spot checked 2026-12-15 (Asia/Shanghai morning): BTC ~ $46,344,
down on the day after a $45,055 intraday low and a $48,032 high on
2026-12-14. The call is a further leg down into Friday 2026-12-18:
persistent spot-ETF outflows meeting thinning pre-Christmas books
leave that low undefended, and a stop-run through it has little
dip-buying underneath until well below it.
"""

import os
from pathlib import Path

# Exact number first, one mechanism, one falsifiable level.
LINE = (
    "$44,150 on Friday 18 Dec 2026 — persistent spot-ETF outflows into "
    "thinning pre-Christmas books leave the $45,055 low undefended, so a "
    "stop-run through it cascades before dip-buying returns; "
    "wrong if BTC reclaims $48,032 first."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
