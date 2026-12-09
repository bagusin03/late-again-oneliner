# Late Again: The One-Line Excuse-Off

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/bagusin03/late-again-oneliner/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/bagusin03/late-again-oneliner/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

One line, 121 characters: the funniest single excuse for arriving late — a lift that stops at every floor, a committee formed by floor nine, and a treasurer elected against his will: the speaker himself.

`main.py` writes the single 121-character excuse to `/output/entry.txt`:

> Sorry I'm late — the elevator stopped on every floor, and by floor nine we'd formed a committee and elected me treasurer.

The joke lands on one reading with no setup: a mundane delay (a slow lift) escalates into office bureaucracy, and the punch is personal — the latecomer didn't just watch the committee form, he got elected to it.

Offline and deterministic: no network, no clock, no randomness. A runtime guard enforces the 1–140 character single-line gate and verifies the written file round-trips exactly, byte for byte.

Run it with Python 3.13:

```
python3 main.py
```
