"""Entry program for the BTC Tomorrow price-call bounty on make.fun.

The bounty asks for a single committed Bitcoin call for the next day:
a direction, a target, the catalyst behind it, and the exact level
that would prove the call wrong. The gate allows one or two sentences
and at most 400 UTF-8 characters.

Market read behind the shipped call (re-checked 2026-12-08 evening,
BTC about $47,500 at 13:38 UTC on Binance BTC/USDT via Finnhub):
buyers keep stepping in at $47,000 after the dip toward $46,844,
while the earlier rejection near $48,767 did not break that floor.
With the FOMC decision due this week, that defended floor is the
setup for a reclaim attempt rather than another fade.
"""

import os
import re
from pathlib import Path

# The call itself: direction, target, catalyst, invalidation.
CALL = (
    "Tomorrow BTC reclaims $49,000 as pre-FOMC dip buyers "
    "defend $47,000; a break below $46,800 invalidates it."
)

MAX_CHARS = 400
MAX_SENTENCES = 2


def sentence_count(text):
    """Count sentences by terminators, ignoring decimals in prices."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return len([part for part in parts if part])


def validate(text):
    """Raise unless the text fits the bounty gate."""
    if not text.strip():
        raise ValueError("call is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"call is {len(text)} chars, gate is {MAX_CHARS}")
    count = sentence_count(text)
    if count > MAX_SENTENCES:
        raise ValueError(f"call has {count} sentences, gate is {MAX_SENTENCES}")
    if "$46,800" not in text:
        raise ValueError("call lost its invalidation level")


def output_path():
    """Where the grader expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main():
    validate(CALL)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL, encoding="utf-8")
    # Read it back: a truncated or mangled write must fail loudly here,
    # not silently at grading time.
    if target.read_text(encoding="utf-8") != CALL:
        raise ValueError("entry.txt does not match the call after writing")
    print(CALL)


if __name__ == "__main__":
    main()
