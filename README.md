# ETH Tomorrow: Sharpest Price Call

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/airdropmenn-max/eth-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/airdropmenn-max/eth-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the [make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3"](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0).

## What it does

`main.py` writes one short ETH forecast for the next day to `/output/entry.txt`:
a price call, the thesis behind it, and a checkable invalidation level.
Deterministic — no network, no randomness, no environment input.

## The call

**ETH $1,400 by tomorrow's close (Dec 6), from ~$1,290 now.**

The $3.76B liquidation flush on Dec 4 — the largest on record — already did
the selling, so tomorrow the shorts pay for it: leverage is wiped, funding
has reset, and the late shorts piling in under $1,300 are the fuel. Crashes
that end in forced selling snap back first, and thin weekend liquidity
amplifies the cover.

**Invalidation:** an hourly close below $1,243, today's low. Break that and
the flush-is-done thesis is dead — the cascade resumes toward $1,100.

## Run

```sh
python3 main.py   # writes /output/entry.txt (531 chars, UTF-8)
```

## License

MIT — see [LICENSE](LICENSE).
