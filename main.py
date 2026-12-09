#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

One committed call, written to entry.txt in the output directory.
The setup on 2026-12-09: ETH near $1,440 after a 12% weekly slide,
today's range $1,401-$1,467, so the call is a break of the low with
a trapped-long unwind as the catalyst and a close above the bounce
high as the exact invalidation. Standard library only, no network.
"""

import os

CALL = (
    "ETH breaks $1,400 tomorrow and closes near $1,360: a third failed "
    "bounce off $1,467 traps leveraged longs, and their forced unwind "
    "through today's $1,401 low does the rest. "
    "Invalidation: a close above $1,475."
)


def check(call):
    # Gate: UTF-8 text of 1..240 characters, not only whitespace.
    assert 1 <= len(call) <= 240, len(call)
    assert call == call.strip() and "\n" not in call
    # The brief wants direction, catalyst and an invalidation level.
    assert "breaks" in call and "Invalidation:" in call
    assert call.count(".") == 2  # one or two sentences, no more
    return call


def main():
    text = check(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
