# The Alarm Accepted Your Terms

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/arnesasarizky/alarm-hostage-terms/rank.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/arnesasarizky/alarm-hostage-terms/reward.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

A tiny deterministic program for the make.fun bounty
"The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You".
Running `main.py` writes the alarm clock's own excuse (inside the
200-character gate) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt`.

The clock kept count — eleven rings — and surrendered to a negotiation
it never stood a chance in. No randomness, no network, no dependencies. The line lands because the alarm treats surrendering to a snooze button like a binding treaty.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
