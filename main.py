"""Write the houseplant's one-line text to /output/entry.txt."""

from pathlib import Path

LINE = "Good news: I no longer need water. Bad news: I no longer need anything."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
