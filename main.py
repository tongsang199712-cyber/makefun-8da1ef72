"""Late-reply excuse, one line, at most 160 characters, no links/handles."""

from pathlib import Path

LINE = (
    "sorry — saw this at 9, replied in my head, "
    "then lived the whole day on the strength of that imaginary text."
)

assert LINE == LINE.strip()
assert "\n" not in LINE
assert "http" not in LINE and "@" not in LINE
assert len(LINE) <= 160, len(LINE)


def main() -> None:
    out_dir = Path("/output") if Path("/output").exists() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
