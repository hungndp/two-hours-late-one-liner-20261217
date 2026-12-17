# Two Hours Late, One Perfect Excuse

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/competitions/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/hungndp/two-hours-late-one-liner-20261217/rank.svg)](https://make.fun/competitions/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/hungndp/two-hours-late-one-liner-20261217/reward.svg)](https://make.fun/competitions/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A tiny Python program that writes one short text message to the boss after
oversleeping by two hours (gate: 1–180 characters, at most 25 words).

> Boss, sorry—woke two hours late, toddler Sharpied 6:30 across my forehead, and wife hid the rubbing alcohol before our 10 a.m. VP meeting.

## Run

```bash
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is
set, otherwise to `/output/entry.txt`. The program validates the character
and word gates, reads the file back, and prints the counts. Standard
library only; output is deterministic.
