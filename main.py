"""Write one line about typing dots that vanish."""

import os

LINE = (
    "They typed for a full minute, then nothing — I'd grabbed "
    "a hot pan barehanded to watch, so their silence left a mark."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
