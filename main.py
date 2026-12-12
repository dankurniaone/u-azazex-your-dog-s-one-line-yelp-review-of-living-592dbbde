import os

LINE = (
    "Four stars. He rehearses phone calls in the kitchen; I've heard the "
    "apology to the landlord 14 times, the landlord zero. At this point "
    "I could make the call."
)


def main():
    assert 1 <= len(LINE) <= 199, "entry outside the 1-199 char gate"
    assert "\n" not in LINE and "  " not in LINE, "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
