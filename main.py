"""One-line McDonald's-style cheeseburger recipe entry.

Writes a single recipe line (at most 160 characters) to
/output/entry.txt, where the grader reads it.
"""

import os

LINE = (
    "Toast a soft sesame bun; sear 45g thin beef patty 90s/side, salt, "
    "melt 1 slice American cheese atop; add 2 pickles, diced onion, "
    "ketchup, mustard; wrap 1 min."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
