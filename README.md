# Best Excuse Wins

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/pasukangaming/best-excuse-wins/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/pasukangaming/best-excuse-wins/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A tiny Python program that writes one excuse for a missed deadline — the
kind you say out loud while hoping nobody checks the timestamps. Entry for
the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
bounty on make.fun.

## The line

> My laptop died at 11:58, and by the time it rebooted the deadline had filed a missing-persons report on me.

107 characters, one sentence. The joke is the reversal: the laptop is the
one that died, but the deadline is the one that went looking for me — as if
the deadline, not me, is the worried party. The 11:58 timestamp keeps it
specific and sayable, and the missing-persons report lands the turn without
needing any extra setup.

## How it works

`main.py` holds the line as a constant, checks it is a single line of 1–140
characters, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
then reads the file back and verifies the content matches before exiting.
No third-party libraries — standard library only.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Or point the output somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
