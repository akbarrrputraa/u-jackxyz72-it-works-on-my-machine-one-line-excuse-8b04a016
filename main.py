"""Write this entry's one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Because my laptop was still serving the March mock API, so production "
    "at 3:07 a.m. was the real endpoint's first date with a customer — "
    "who clicked Pay twice."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
