#!/usr/bin/env python3
"""Write the one-line entry for the dog's Yelp review competition."""

import os

LINE = (
    "One star for portion control: he weighs my dinner to the gram, "
    "then eats cake standing over the sink so it 'doesn't count'."
)


def main() -> None:
    # Competition gate: one UTF-8 line, 1-199 characters, not blank.
    assert 1 <= len(LINE) <= 199
    assert LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
