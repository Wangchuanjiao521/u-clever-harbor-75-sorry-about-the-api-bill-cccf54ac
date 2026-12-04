from pathlib import Path

ENTRY = 'Good news: the bug is fixed. Bad news: I fixed it 4,000 times overnight.'


def main() -> None:
    """Write the entry text to the output file."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
