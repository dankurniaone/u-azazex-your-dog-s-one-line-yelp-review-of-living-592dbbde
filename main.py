import os
from pathlib import Path

LINE = (
    "2 stars: He whispers 'sorry' to the blue kitchen chair he bumps, "
    "but when he steps on my paw it's 'you were right there.' "
    "I was. I live there. The hallway is mine after 9pm. Still staying."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
