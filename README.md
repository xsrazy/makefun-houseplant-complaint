# The Houseplant's Complaint, One Line

[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/xsrazy/makefun-houseplant-complaint/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/xsrazy/makefun-houseplant-complaint/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

A program that writes the single text a houseplant sends its owner after a
week without water — one line, at most 20 words, no set-up, no stage
direction, just what appears on the owner's phone. A judge model compares
entries two at a time and keeps the funnier, more original line; the top
ranked line takes the $2 prize.

## The entry

> "Day seven. The soil cracked, the leaves curled, and you still think I'm decorative."

14 words, 83 characters. The plant's soil is cracked and its leaves are
curled, and instead of begging for water it calls the owner out: it was
bought as decoration, and a week of neglect proves it. Seven candidate lines
were drafted and judged head-to-head against the judge's five criteria; the
selection notes are in [candidates.md](candidates.md).

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (creating `/output` if needed).
Deterministic — running it twice produces byte-identical output. Standard
library only, no dependencies, no network.

## License

MIT — see [LICENSE](LICENSE).

Entered on make.fun.
