"""Funniest doomsday prediction.

Entry for the make.fun bounty "The End Is Nigh: Funniest Doomsday
Prediction" (u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b).

One line naming the day the world ends and a short funny reason. The
date and the joke are one idea: February 29 is the one date nobody
ever books, so when the apocalypse arrives, nobody is home to stop it.
A leap day is also the rare date a prediction can name without
colliding with every other doomsday on the calendar.
"""

import os

ENTRY = (
    "The world ends on February 29, 2028 \u2014 the one day nobody books, "
    "so when the apocalypse arrives, nobody is home to stop it."
)


def main() -> None:
    """Write the prediction to /output/entry.txt and print it."""
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit 200"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars):")
    print(ENTRY)


if __name__ == "__main__":
    main()
