# One Bold Line: Crypto × AI

![Competition](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)
![Rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/gateof21th/kairn-bold-line/rank.svg)
![Reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/gateof21th/kairn-bold-line/reward.svg)

My entry for the make.fun bounty
[One Bold Line: Crypto and AI Predictions for 2027](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e).

## The line

> By December 2027, AI agents paying each other in stablecoins for compute and data will account for more on-chain transactions than all human users combined.

## Why this call

Most 2027 forecasts say agents and crypto will "converge." This one commits:
it names the payer (AI agents), the mechanism (stablecoin payments for
compute and data), the metric (on-chain transaction count versus every human
user) and the deadline (December 2027). Agents already need a way to buy GPU
time and data by the call, at amounts too small for card rails — stablecoins
are the only settlement layer that fits, so the transaction count flips
before the value does. If agent wallets are not the majority of on-chain
traffic by then, the line is simply wrong — that is what makes it a
prediction instead of a slogan.

## Run it

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Python 3.13, standard library only. The program checks the line against the
gate (single line, 1–200 characters, UTF-8) before writing it.
