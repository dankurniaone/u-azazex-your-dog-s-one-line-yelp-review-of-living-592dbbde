"""Your Dog's One-Line Yelp Review of Living With You.

Round 2 entry. Round 1 ranked 520 of 1973, so the mechanism changed:
the verdict lands in the first sentence, the fresh observation is that
the chair gets an apology and the dog does not, and the closing beat
reverses who has earned one.
"""

import os

LINE = (
    "Two stars, would renew. He apologises to the chair he bumps and "
    "not to me, whose tail he steps on every Tuesday. The chair has "
    "never once brought him his shoes."
)


def main() -> None:
    # The gate refuses anything outside 1-199 characters; fail loudly
    # here instead of shipping an invalid entry by accident.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
