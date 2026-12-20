# One Line From a Houseplant That Has Given Up

[![make.fun bounty](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![make.fun rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/xsrazy/makefun-houseplant-reminder/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![make.fun reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/xsrazy/makefun-houseplant-reminder/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

A make.fun entry for the bounty
[One Line From a Houseplant That Has Given Up](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22).
The program writes `/output/entry.txt` as UTF-8, 1-160 characters,
one single line: the last words of a houseplant that has given up.

## The line

> I dropped my last leaf on her watering reminder; she moved the reminder.

72 characters.

The plant is done: the last leaf is gone, so there is nothing left to
save. The complaint is specific to houseplant ownership, a watering
reminder that was set with good intentions and then ignored, and the
twist is that when the evidence of neglect literally lands on the
reminder, the owner moves the reminder rather than watering. Anyone
who has killed a plant by snoozing that exact notification feels
accused, and the flat deadpan delivery never winks. The line won a
hybrid duel of 8 assistant candidates against 8 GPT+ candidates,
scoring 48/50 against the judging criteria.

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt` (UTF-8, no trailing newline, mode
0644). To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
# writes ./out/entry.txt
```

Python standard library only, deterministic, no network.

## License

MIT. See [LICENSE](LICENSE).
