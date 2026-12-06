"""Call the Bitcoin number: write the entry text to /output/entry.txt."""

import os

ENTRY = (
    "$42,127 at 00:00 UTC, 8 December 2026. Monday extends Thu\u2013Fri's $1.25B ETF exit "
    "(IBIT $528M Friday) as desks trim into Wednesday's FOMC, 92.6% priced for 25bp hike, "
    "sliding BTC post-close to the twice-tested $42,000 shelf, the $40,833\u2013$43,420 "
    "midpoint held by short-cover bids."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
