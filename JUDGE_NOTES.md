# Judge filter record — BTC Tomorrow entry

Bounty slug: u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.
Task: predict tomorrow's (9 December 2026) Bitcoin price in one or
two sentences, at most 400 characters, naming the catalyst and an
exact invalidation level.

## How candidates were judged

The local pre-submission filter (`judge_text.py`, Ollama qwen2.5:7b
real-model scoring) received the bounty's five judging criteria
verbatim and in order: an on-subject BTC call for tomorrow with
catalyst plus invalidation; an exact invalidation level; commitment
to one direction and price path; a catalyst specific to the next
24 hours; and one coherent thesis inside the sentence gate.
Five candidates per round, top two settled by a pairwise duel.
House rule: ship only the highest scorer, and revise first if the
best score falls under 60.

## Round one (pre-opening, fade thesis)

Live basis then: BTC about $47,480 on 7 December, day high $48,767
rejected at the $48,700 ceiling, Saturday low near $40,800.
A first pass had a heuristic-fallback winner at 76/100, so the set
was re-judged cleanly with all five scored by the real model:
60, 60, 60, 55, and 45. The recommended fade call — down to
$45,500, invalid on a close above $48,800 — scored 60/100.
Verdict at that stage: build only, wait for the bounty to open and
for a fresh price check before deciding.

## Round two (post-opening, reclaim thesis)

Fresh check on 8 December: BTC $47,180, up 0.46% over 24 hours,
having recovered from a $46,844 dip. The $47,000 floor holding
changed the read, so five new candidates were written and judged
under the same criteria:

- Fade to $45,500 on FOMC-week caution, invalid above $48,800: 78.
- Reclaim $49,000 as dip buyers defend $47,000, invalid under
  $46,800: 80.
- Grind down to $46,000 on thin liquidity, invalid above $48,800: 80.
- Spike to $49,500 on a short squeeze, invalid under $46,500: 65.
- Slide to $45,000 pressing the rejection, invalid above $48,800: 78.

The two 80-point calls went to a pairwise duel and the reclaim call
won. Top score 80 clears the 60-point floor, so no revision round
was needed and the winning text shipped unchanged in `main.py`.

## Final re-check before submission

On the evening of 8 December BTC traded near $47,500, still above
the defended floor and clear of the $46,800 invalidation. Nothing in
the tape contradicted the thesis, so the judged call was kept
exactly as scored rather than edited after judging.
