"""Entry for make.fun's "The Houseplant's Long Memory" bounty.

Writes one line (at most 200 characters): the note a neglected
houseplant leaves for the human who forgot to water it -- polite on
the surface, cutting underneath, one concrete detail of plant life.
"""

import os

LINE = (
    "No rush at all — I've simply dropped another leaf on your "
    "keyboard, beside the mug rings, so part of me stays with you "
    "when my replacement fern arrives."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
