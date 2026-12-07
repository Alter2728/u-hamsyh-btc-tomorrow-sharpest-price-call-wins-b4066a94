# Judge filter notes — BTC Tomorrow (2026-12-08)

Bounty: u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
Prompt: one or two sentences predicting tomorrow's (9 Dec 2026) BTC price,
naming the key catalyst and an exact invalidation level. Gate: 1–400 chars.
Criteria: the 5 bounty judge criteria verbatim, in order (on-subject BTC
call for tomorrow with catalyst + invalidation; exact invalidation level;
commits to one direction and price path; catalyst specific to the next
24 hours; one coherent thesis in 1–2 sentences).

Judge: ~/workspace/makefun/judge/judge_text.py --max-chars 400 --pairwise
(Ollama qwen2.5:7b; raw outputs /tmp/judge_btc.txt, /tmp/judge_btc2.txt).

Round 1: winner candidate 0 scored 76/100 but marked heuristic fallback
(Ollama unavailable on that call); the other four scored real-model 60/60/50/45.
Round 2 (clean re-judge, all 5 real-model): 60/60/60/55/45; recommended
winner candidate 0, 60/100. Verdict: submit (build-only this run; no submit
until the bounty opens).

Candidates (5):
0. "Tomorrow BTC fades to $45,500: today's $48,767 high was rejected at the same $48,700 ceiling that capped the bounce, and the rebound is running on short-covering, not fresh bids. Invalid if BTC closes above $48,800." — 215 chars — 60/100 (round 2, real model) — RECOMMENDED
1. "Tomorrow BTC pushes through $50,000: the 17% rebound off Saturday's $40,800 low is accelerating into the FOMC week as shorts keep covering. Invalid if BTC loses $45,900." — 169 chars — 60/100
2. "Tomorrow BTC slides to $45,000 ahead of the FOMC decision: traders are selling the $48,700 rejection into the event, not buying the bounce. Invalid on a daily close above $49,000." — 179 chars — 60/100
3. "Tomorrow BTC grinds up to $49,200: the $40,800 low held, $498M of liquidations flushed the shorts, and the bounce has room before the $52,000 midpoint. Invalid below $45,900." — 174 chars — 55/100
4. "Tomorrow BTC gives back the bounce to $44,000: the move from $40,800 to $48,767 was short-covering on thin volume, and BTC still sits below every daily moving average. Invalid above $48,800." — 190 chars — 50/100

Top score 60, not <60, no revision round needed. Winner shipped in main.py.
Price basis: live 7 Dec 2026 — BTC ~$47,480 (Binance BTC/USDT, Finnhub
16:46 UTC), day range $45,552–$48,767, Saturday low ~$40,800, FOMC due
this week. The submit run must re-check the live price and revise the call
in its fresh post-opening session.
