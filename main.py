"""AI Stocks or Bitcoin: one line, one year out.

Writes the entry line to /output/entry.txt for the program/v1 harness.
The line commits to one side for the next 12 months, as the brief asks:
conviction first, then clarity, in 180 characters or fewer.
"""

from pathlib import Path

LINE = (
    "Bitcoin wins: AI stocks must justify trillion-dollar capex every quarter, "
    "while Bitcoin only needs 21 million coins and one more treasury to panic-buy scarcity."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("out/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
