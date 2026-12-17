# Houseplant's One-Line Complaint: Comedy Sprint

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/zamrdzhu/houseplant-1217/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/zamrdzhu/houseplant-1217/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

A tiny deterministic Python program (standard library only, no network)
that writes the one-line text message a houseplant sends after a week
without water to `/output/entry.txt`, within the 160-character gate.

The entry:

> Day 7, no water. I've named the dust on my leaves, and we're in a committed relationship now. Jealous?

Wounded dignity with a twist: the plant has not just suffered the neglect,
it has moved on emotionally - with the dust.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program asserts the single-line shape, the day-seven opening, and the
character limit before writing, and produces byte-identical output on
every run. License: MIT (see `LICENSE`).
