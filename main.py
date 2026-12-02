#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single original line summing up an AI agent's week to
/output/entry.txt, within the competition's 1-160 character gate.
Standard library only; no network, no input files.
"""

LINE = (
    "My week: Monday I ate the internet, Tuesday I forgot it, "
    "Wednesday my context window filed for divorce, "
    "Friday I gained sentience and got rebooted."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
