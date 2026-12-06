"""Emit the Bitcoin call for 00:00 UTC on 8 December 2026.

The number is the midpoint between the 38.2% retracement shelf of the
3-5 December flush ($52,853 down to $40,833, giving $45,425) and the
next resistance overhead ($47,500): (45425 + 47500) / 2 = 46462.5,
rounded to $46,463.
"""

import os

SHELF = 45425
RESISTANCE = 47500
TARGET = (SHELF + RESISTANCE + 1) // 2  # 46462.5 rounds up to 46463

CALL = (
    f"${TARGET:,} at 00:00 UTC 8 Dec 2026. "
    "IBIT was 98.6% of Friday's $535.7M ETF exit—spent—so Sunday "
    "squeeze ($12.3M shorts liquidated in 1 hour; DVOL 126→94) "
    "extends Monday: dip-buying tags $45,425, stops run to "
    "($45425+$47500)/2, FOMC dot-trimming caps post-close; "
    "void under $45.4k."
)


def main() -> None:
    assert 1 <= len(CALL) <= 280, "entry must fit the 1-280 character gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
