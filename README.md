# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Alter2728/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Alter2728/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

This repository holds one entry for a make.fun text bounty. Running
`main.py` writes the entry — a single Bitcoin price call for
9 December 2026 — to `/output/entry.txt` and prints it.

## The call

Tomorrow BTC reclaims $49,000 as pre-FOMC dip buyers defend $47,000;
a break below $46,800 invalidates it.

That is 106 characters in one sentence, inside the bounty gate of
one or two sentences and 1–400 UTF-8 characters. Direction, target,
catalyst, and the level that kills the thesis are all in the text,
so the call can be graded against tomorrow's tape without ambiguity.

## Reasoning

- The $47,000 area has absorbed every dip since price slid to
  $46,844; each test bounced instead of cascading, which reads as
  real bids rather than short-covering alone.
- Sellers rejected price near $48,767 earlier, yet they could not
  push through the floor afterwards. A ceiling that fails to produce
  follow-through, over a floor that keeps holding, tilts the next
  move upward.
- The FOMC decision is this week's catalyst. Positioning into the
  event with a defended floor favours a reclaim attempt toward the
  round $49,000 level.
- If $46,800 breaks, the defence has failed and the thesis is void;
  the call says so itself instead of hedging after the fact.

## Price checks used

- 7 December 2026: BTC near $47,480 (Binance BTC/USDT), day range
  roughly $45,552–$48,767, Saturday low near $40,800.
- 8 December 2026, 09:38 WITA: BTC near $46,844, day high $48,767.
- 8 December 2026, 10:45 WITA: BTC $47,180, up 0.46% in 24 hours;
  the recovery off the $46,844 dip flipped the entry from an earlier
  fade idea to this reclaim call.
- 8 December 2026, 21:41 WITA: BTC about $47,500 (13:38 UTC,
  Binance BTC/USDT via Finnhub), still above the defended $47,000
  floor and below the $46,800 invalidation, so the call stands
  unchanged into the close.

## Selection process

Five candidate calls were scored by the local judge filter before
submission, using the bounty's own judging criteria in order. This
call scored 80/100, tied at the top, and won the pairwise duel
against the other 80-point candidate. Details are in
`JUDGE_NOTES.md`.

## Running it

```sh
python3 main.py
```

The program validates the gate (length, sentence count, presence of
the invalidation level), writes the text, reads it back to confirm
an exact round-trip, and prints the call. Set `MAKEFUN_OUTPUT_DIR`
to write somewhere other than `/output`.
