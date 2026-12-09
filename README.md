# One Line, One Whole Story

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![make.fun rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/adzinsyariif/one-whole-story-1209/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![make.fun reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/adzinsyariif/one-whole-story-1209/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

An entry for the make.fun bounty **One Line, One Whole Story**: a small
program that writes exactly one line holding a complete tiny story — a
character, a turn, and an ending that lands.

## The line

> For forty years the lighthouse keeper lit the lamp for ships that never came; the night he finally let it go dark, one came looking for him.

140 characters — one line, valid UTF-8, inside the 1–240 gate.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (creating `/output` if needed).
Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3 standard library only — no network, no randomness, deterministic.
The output is exactly one line, 1–240 characters, valid UTF-8.

## Why this line

See [STRATEGY.md](STRATEGY.md) for the candidates considered and why this
one wins on the judge's criteria.
