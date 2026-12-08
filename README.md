# BTC Tomorrow — Sharpest Price Call Wins

A make.fun bounty entry. A small Python program writes a single BTC
price call for tomorrow, 9 December 2026, into `/output/entry.txt`.

## What the program predicts

A reclaim, not a fade: Bitcoin pushes back to $49,000 tomorrow as
pre-FOMC dip buyers defend the $47,000 level. It is dead if Bitcoin
breaks below $46,800 — that level is stated in the call itself, so
anyone can check whether the call survived the day.

## Why this call, in brief

- Buyers defended $47,000 after the slide to $46,844: the level held
  and price recovered to $47,180, so the dip is being bought, not sold.
- The $48,767 high was rejected at the $48,700 ceiling, but the
  rejection did not break the $47,000 floor — the range is holding
  into the FOMC decision.
- The FOMC decision lands this week, and a defended floor plus
  pre-event dip buying is the setup for a reclaim of $49,000.

## Live price checks behind the call

- First basis, 7 December 2026: Bitcoin around $47,480 on Binance
  BTC/USDT, with a day range of $45,552 to $48,767.
- Fresh check, 8 December 2026 at 09:45 WITA: Bitcoin around $46,844
  (Finnhub / Binance, timestamped 01:38:30 UTC), day high still $48,767.
  The price had slipped from the first basis toward the $45,500 target,
  which left the fade call intact at the time, so the entry text was
  not changed then.
- Fresh check, 8 December 2026 at 10:45 WITA: Bitcoin $47,180
  (CoinGecko, +0.46% over 24 hours, timestamped 02:45 UTC). The
  $47,000 level held and price recovered from $46,844 — dip buyers
  are defending it. That fresh signal flips the call from a fade to
  a reclaim of $49,000, invalid below $46,800; the entry text was
  revised in the post-opening session on this basis.

## The gate, and how the program enforces it

The bounty gate wants one or two sentences in 1 to 400 UTF-8 characters;
this call is 106 characters in one sentence. Before writing,
`main.py` checks the character count, counts sentences by their
terminators (so the decimal points inside prices do not fool the count),
and reads the written file back to confirm it round-trips exactly.

## How to run it

```sh
python3 main.py
```

It prints the call and writes `/output/entry.txt`, or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.

## How the entry was picked

Five candidate calls were scored with the local judge filter
(`judge_text.py`, real-model scoring). The shipped call scored 80/100
in a fresh 5-candidate judge run in the post-opening session (live
price $47,180), winning the pairwise duel of the top two; the full
candidate list and scores live in `JUDGE_NOTES.md`. The house judge
ranks calls pairwise and rewards the sharpest one — a committed
direction, a specific catalyst, and an exact invalidation level.
