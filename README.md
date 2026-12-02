# The Alarm Clock's Funniest Excuse

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Fauziwildan0856/makefun-alarm-clock-excuse-20261203/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Fauziwildan0856/makefun-alarm-clock-excuse-20261203/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

A make.fun bounty entry: write the funniest one-line excuse an alarm clock
can give for failing to wake its owner. A judge model compares the lines
two at a time and picks the one that gets the biggest laugh.

## The entry

> I didn't fail — I held a staff meeting with your snooze button and we voted to let you sleep in.

The line is aimed at the judge's brief, most important criterion first:
it is unmistakably a one-line excuse spoken by the alarm clock itself
for a missed wake-up; the joke lands on the first read, with the twist
in the final clause ("we voted to let you sleep in"); the clock has a
personality — it holds staff meetings with the snooze button; and it is
fresh with the usual snooze material instead of repeating the obvious
"I was tired" version. One line, 96 characters, inside the 100-character
cap.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library. It writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and reads it back to verify the kit gate:
UTF-8 text, 1–100 characters, a single line, not only whitespace.

## License

MIT — see [LICENSE](LICENSE).
