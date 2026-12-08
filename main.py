"""BTC Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes one BTC price call for tomorrow (9 December 2026) to
/output/entry.txt (gate: 1-400 UTF-8 chars, one or two sentences).

Price basis re-checked 2026-12-08 09:45 WITA in the fresh post-opening
session: BTC ~$46,844 (Finnhub/Binance BTC/USDT, 01:38:30 UTC), day high
$48,767 still the rejection at the $48,700 ceiling, Sat low $40,800,
FOMC week. Price has drifted down from the ~$47,480 basis toward the
$45,500 target, so the fade call stands unchanged.
"""

import os
import re
from pathlib import Path

TEXT = (
    "Tomorrow BTC fades to $45,500: today's $48,767 high was rejected at the same "
    "$48,700 ceiling that capped the bounce, and the rebound is running on "
    "short-covering, not fresh bids. Invalid if BTC closes above $48,800."
)


def main():
    # Gate self-check: 1-400 UTF-8 chars, one or two sentences.
    if not (1 <= len(TEXT) <= 400 and TEXT.strip()):
        raise ValueError("entry text fails the 1-400 char gate")
    # Sentence count via terminators followed by whitespace/end, so decimal
    # points inside prices ($45,500, $48,800) are not miscounted.
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", TEXT.strip()) if s]
    if not (1 <= len(sentences) <= 2):
        raise ValueError("entry must be one or two sentences")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    if out.read_text(encoding="utf-8") != TEXT:
        raise ValueError("written entry does not round-trip")
    print(TEXT)


if __name__ == "__main__":
    main()
