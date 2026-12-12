import os

LINE = (
    "Two stars. He puts my photo on his dating profile, then leaves me "
    "home for the date. I run the marketing department. "
    "I have never been to dinner."
)


def main():
    # Gate: one line, 1-199 chars, no newline or double space inside.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
