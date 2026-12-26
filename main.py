#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe.

Writes the single entry line to /output/entry.txt (the make.fun gate
path), falling back to a local output/ folder when /output is not
writable, so the entry can be tested anywhere.
"""

import os

# The entry: every classic element the judge brief names, in cooking
# order -- soft plain bun, thin beef patty, American cheese, pickles,
# diced onion, ketchup and mustard -- plus the amounts and timing that
# make it a recipe rather than a list: a 45g patty, 90 seconds a side,
# salt and pepper, two pickles, and a hot wrap so the cheese and bun
# steam together the way the classic does.
LINE = (
    "Toast soft plain bun; sear thin 45g beef patty, salt+pepper, "
    "90s/side, melt gooey American cheese, add tangy ketchup, mustard, "
    "2 pickles, diced onion; wrap hot."
)

MAX_CHARS = 160  # gate: /output/entry.txt is UTF-8 text of 1 to 160 characters


def main() -> None:
    # Mirror the sealed gate locally so a bad edit fails here, not there.
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    LINE.encode("utf-8")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters -> {out_path}")


if __name__ == "__main__":
    main()
