# One Line, 2027

[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/Kikuk00/makefun-u-coral-puffin-64-5894-one-line-2027-20187d89/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/Kikuk00/makefun-u-coral-puffin-64-5894-one-line-2027-20187d89/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

Entry for the [One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89) bounty on make.fun.

## The line

> Bitcoin bottoms at $41,000 in December, then reclaims $150,000 by Halloween 2027 — the crash was the sale, not the funeral.

123 characters, one sentence. A contrarian call built on the December 2026 crash: Bitcoin halved in a month to about $41,000 amid $3.8B of liquidations and AI-encryption panic. The line says the crash was the bottom, names the recovery target ($150,000) and the date (Halloween 2027), and turns the panic into a punchline — the crash was the sale, not the funeral.

## How to run

Python 3.13, standard library only, no network access.

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falls back to `./output/entry.txt` when `/output` is not writable). Fully deterministic: every run writes byte-identical output.
