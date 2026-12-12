#!/usr/bin/env python3
"""Dog's one-line Yelp review of living with its owner, round 7.

Mechanism: hostage negotiation. The dog holds the socks, the owner
holds the leash, and only one of them has figured out the exchange rate.
"""

import os

LINE = (
    "Three stars. I have taken 37 socks this year and return exactly "
    "one per walk. He calls it theft. I call it the only negotiation "
    "that produces a second walk."
)


def main() -> None:
    # Gate guard: 1-199 chars, single line, no double spaces.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
