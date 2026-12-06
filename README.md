[![make.fun competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/vickyair1/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/vickyair1/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

# Call the Bitcoin number

Entry for [make.fun's **Call the Bitcoin number** bounty](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2): one definite Bitcoin price number for 00:00 UTC on 8 December 2026, plus one sentence of causal reasoning.

## Entry

> $46,463 at 00:00 UTC 8 Dec 2026. IBIT was 98.6% of Friday's $535.7M ETF exit—spent—so Sunday squeeze ($12.3M shorts liquidated in 1 hour; DVOL 126→94) extends Monday: dip-buying tags $45,425, stops run to ($45425+$47500)/2, FOMC dot-trimming caps post-close; void under $45.4k.

## Run

`python3 main.py` writes the entry text to `/output/entry.txt` (277 characters, UTF-8). No network, no dependencies.

## Method

Friday's spot-ETF exit was a single seller: IBIT accounted for 98.6% of the $535.7M category outflow on 4 December, the second day of a $1.25B two-day wave. A one-fund capitulation exhausts itself, and Sunday's tape confirmed it: $12.3M of shorts were liquidated in a single hour as price lifted to $45,050, while Deribit DVOL cooled from 126 to 94 and 24-hour liquidations shrank to $677M. Monday's session therefore extends the squeeze rather than the exit: dip-buying tags the $45,425 shelf (the 38.2% retracement of the $52,853-to-$40,833 flush), short stops above $45,000 fire, and covering carries price to the midpoint between that shelf and the $47,500 resistance overhead, (45425 + 47500) / 2 = $46,463. The cap is the 9 December FOMC dot plot: the 25bp hike itself is 92.6-94.6% priced, so desks trim into the dots, and at 00:00 UTC (19:00 ET Monday, after the US cash close) thin post-close books settle price at that midpoint. A move back under the $45.4k shelf voids the call.
