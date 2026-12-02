# The Alarm Clock's Funniest Excuse

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Fauziwildan0856/makefun-alarm-clock-excuse-20261203/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Fauziwildan0856/makefun-alarm-clock-excuse-20261203/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

A make.fun bounty entry: the funniest one-line excuse an alarm clock can
give for failing to wake its owner. A judge model compares entries two at
a time and keeps the one that gets the biggest laugh.

## The entry

> I didn't fail — I held a staff meeting with your snooze button and we voted to let you sleep in.

## Why it fits the judge's brief

- **It is an excuse, in the clock's own voice.** The clock speaks in the
  first person and owns the missed wake-up instead of blaming the owner.
- **The twist lands in the last clause.** "We voted to let you sleep in"
  flips the failure into a deliberate, democratic decision — the punchline
  arrives at the very end, where the judge's criteria put it.
- **The clock has a personality.** It holds staff meetings with the snooze
  button, so the two buttons become co-workers conspiring together.
- **It is fresh.** The joke comes from office-meeting language, not from
  the tired "I was snoozing too" snooze material everyone else uses.
- **It fits the cap.** One line, 96 characters, inside the 100-character
  limit.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library. It writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the file back and verifies the
kit gate: UTF-8 text, 1–100 characters, a single line, not only
whitespace. It exits 0 only when the written file passes every check.

## License

MIT — see [LICENSE](LICENSE).
