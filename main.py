import os

LINE = (
    "Four stars. The vacuum starts at 9:04 and we both hide behind "
    "the sofa. He is 34, I am 6, and only one of us is allowed "
    "to be scared."
)


def main():
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 gate"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
