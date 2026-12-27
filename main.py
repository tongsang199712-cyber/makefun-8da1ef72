"""Write the one-line entry to entry.txt."""

from pathlib import Path

LINE = (
    "sorry, saw this at 9, replied in my head, "
    "then lived the whole day on the strength of that imaginary text"
)

assert "\n" not in LINE
assert len(LINE) <= 160, len(LINE)


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
