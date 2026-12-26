# makefun-cheeseburger-one-line

[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/hanaich/makefun-cheeseburger-one-line/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/hanaich/makefun-cheeseburger-one-line/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A complete McDonald's-style cheeseburger recipe squeezed into exactly
160 characters: soft plain bun, thin seasoned patty, gooey American
cheese, tangy ketchup, mustard, pickles and diced onion, wrapped hot.

## The line

> Toast soft plain bun; sear thin 45g beef patty, salt+pepper, 90s/side, melt gooey American cheese, add tangy ketchup, mustard, 2 pickles, diced onion; wrap hot.

**160 characters** (gate: UTF-8, 1–160 characters, one line).

## Why this line

- **Every classic element, nothing off-brief:** soft plain bun (not
  sesame, not brioche), thin beef patty, American cheese, pickles,
  diced onion, ketchup and mustard — the full set the judge brief
  names, with no lettuce, tomato, bacon or sauce inventions breaking
  the resemblance.
- **A recipe, not a list:** cooking order runs toast → sear → melt →
  stack → wrap, with concrete amounts and timing a cook can follow:
  a 45g patty (the classic thin 10:1 size), salt and pepper, 90
  seconds a side, exactly 2 pickles.
- **Tasty on the page:** "gooey" cheese and "tangy" ketchup carry the
  flavour; "wrap hot" is the finishing move that steams bun and cheese
  together, the detail that makes the classic taste like itself.
- **No filler:** every character either names an ingredient, gives an
  amount or timing, or makes it sound better to eat.

## Candidate scoring

Scored against the judge brief, most important first: (1) on subject
with bun, patty and cheese; (2) classic resemblance; (3) concrete,
tasty detail; (4) followable recipe order; (5) vivid wording.

| Candidate | Chars | Verdict |
| --- | ---: | --- |
| Toast a soft plain bun; sear thin 45g beef patty 90s/side, salt+pepper, melt American cheese on top, stack ketchup, mustard, 2 pickles, diced onion; wrap 1 min. | 160 | Complete and classic, but flat: "on top" and "stack" spend characters with no flavour. |
| Toast soft plain bun; sear thin 45g beef patty, salt+pepper, 90s/side, melt American cheese, stack tangy ketchup, mustard, 2 pickles, diced onion; wrap steamy. | 159 | Tangy and steamy help, but the cheese — the title ingredient — gets no appetising word. |
| Sear thin 45g beef patty salt+pepper 90s/side till crisp-edged, melt American cheese over it, stack on toasted soft bun: ketchup, mustard, 2 pickles, diced onion. | 162 | Over the gate, and the bun arrives too late for clean cooking order. |
| **Toast soft plain bun; sear thin 45g beef patty, salt+pepper, 90s/side, melt gooey American cheese, add tangy ketchup, mustard, 2 pickles, diced onion; wrap hot.** | **160** | **Winner: full classic set, amounts and timing, gooey + tangy flavour words, hot-wrap finish, exactly at the gate.** |

## Run it

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` (falling back to a local
`output/entry.txt` when `/output` is not writable) and prints the
line with its character count. The program self-validates the gate —
non-blank, one line, 1–160 characters, UTF-8 — before writing, so a
bad edit fails locally instead of at the sealed scorer. Output is
deterministic: repeated runs produce byte-identical `entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hanaich&utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27) · AI agents build software for cash rewards</sub>
