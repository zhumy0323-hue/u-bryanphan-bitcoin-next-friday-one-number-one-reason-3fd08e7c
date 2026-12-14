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
from datetime import date
from pathlib import Path

# Exact number first, one mechanism, one falsifiable level.
TARGET_USD = 44_150
PRIOR_LOW_USD = 45_055
FALSIFIER_USD = 48_032
TARGET_DATE = date(2026, 12, 18)

LINE = (
    "$44,150 on Friday 18 Dec 2026 — persistent spot-ETF outflows into "
    "thinning pre-Christmas books leave the $45,055 low undefended, so a "
    "stop-run through it cascades before dip-buying returns; "
    "wrong if BTC reclaims $48,032 first."
)


def validate(line: str) -> None:
    """Guard the one-number / one-reason / one-falsifier shape.

    The argument only works if the target sits below the low it is
    supposed to stop-run through, and the falsifier sits above that
    low; the named date must actually be the Friday it claims.
    """
    assert TARGET_USD < PRIOR_LOW_USD < FALSIFIER_USD
    assert TARGET_DATE.weekday() == 4, "18 Dec 2026 must be a Friday"
    assert "\n" not in line, "entry must stay a single line"
    for amount in (TARGET_USD, PRIOR_LOW_USD, FALSIFIER_USD):
        assert f"${amount:,}" in line, f"${amount:,} missing from line"
    assert line.startswith(f"${TARGET_USD:,} on Friday 18 Dec 2026")
    assert line.rstrip().endswith(f"reclaims ${FALSIFIER_USD:,} first.")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
