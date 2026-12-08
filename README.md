# BTC Tomorrow — Sharpest Price Call Wins

A make.fun bounty entry. A small Python program writes a single BTC
price call for tomorrow, 9 December 2026, into `/output/entry.txt`.

## What the program predicts

A fade, not a breakout: Bitcoin gives back the bounce and trades down
toward $45,500 tomorrow. The call points at the day's $48,767 peak being
turned away at the same $48,700 ceiling that stopped the earlier bounce,
and argues the rebound is short-covering rather than new buying. It is
dead if Bitcoin closes above $48,800 — that level is stated in the call
itself, so anyone can check whether the call survived the day.

## Why this call, in brief

- The $48,700 ceiling capped the bounce twice, and the second test
  (the $48,767 high) was rejected the same way as the first.
- The move up from Saturday's $40,800 low ran on shorts covering, not
  on fresh bids stepping in.
- The FOMC decision lands this week, and traders are selling the
  rejection into the event instead of chasing the bounce.

## Live price checks behind the call

- First basis, 7 December 2026: Bitcoin around $47,480 on Binance
  BTC/USDT, with a day range of $45,552 to $48,767.
- Fresh check, 8 December 2026 at 09:45 WITA: Bitcoin around $46,844
  (Finnhub / Binance, timestamped 01:38:30 UTC), day high still $48,767.
  The price had slipped from the first basis toward the $45,500 target,
  which left the fade call intact, so the entry text was not changed.

## The gate, and how the program enforces it

The bounty gate wants one or two sentences in 1 to 400 UTF-8 characters;
this call is 215 characters across two sentences. Before writing,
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
(`judge_text.py`, real-model scoring). The shipped call scored 60/100
on a clean re-judge; the full candidate list and scores live in
`JUDGE_NOTES.md`. The house judge ranks calls pairwise and rewards the
sharpest one — a committed direction, a specific catalyst, and an exact
invalidation level.
