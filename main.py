"""Explain Your Job to Grandma — one line to /output/entry.txt.

Cloud engineering translated into furniture: invisible shelves
rented out for other people's photos. The joke lands on the
3 a.m. page, when one of those shelves sneezes and the engineer
is the one who has to get up for it.
"""

import os

LINE = (
    "Grandma, I'm a cloud engineer: I rent invisible shelves for "
    "other people's photos, then get paged at 3 a.m. when a shelf "
    "sneezes."
)


def main() -> None:
    # Gate check, mirrored locally so a bad edit fails here first:
    # one sentence, at most 25 words and 200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE.startswith("Grandma,"), LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
