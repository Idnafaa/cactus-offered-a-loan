"""A thirsty houseplant files its complaint by text.

The joke is built from three beats: the length of the neglect, the
absurd rationing it forced, and the neighbour whose pity proves how
bad things have become. Keeping the beats separate makes the timing
easy to check before anything is written out.
"""

import os
from pathlib import Path

MAX_CHARS = 160

NEGLECT = "Seven days, no water"
RATIONING = "I'm rationing my own shadow"
PITY = "the cactus (THE CACTUS) just offered me a loan"


def compose() -> str:
    """Assemble the plant's message with its offended punctuation."""
    return f"{NEGLECT}: {RATIONING}, and {PITY}."


def check(line: str) -> None:
    """Refuse anything the sealed gate would reject."""
    if not line.strip():
        raise ValueError("the plant said nothing")
    if "\n" in line:
        raise ValueError("one line only")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars exceeds {MAX_CHARS}")


def output_dir() -> Path:
    """Prefer the harness directory, then its alias, then /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    line = compose()
    check(line)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
