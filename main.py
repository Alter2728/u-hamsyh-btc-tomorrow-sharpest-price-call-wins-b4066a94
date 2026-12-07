"""BTC Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes one BTC price call for tomorrow (9 December 2026) to
/output/entry.txt (gate: 1-400 UTF-8 chars, one or two sentences).
"""

import os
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
    if TEXT.count(".") < 1 or TEXT.count(".") > 2:
        raise ValueError("entry must be one or two sentences")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
