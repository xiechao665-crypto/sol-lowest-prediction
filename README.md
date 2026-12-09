# sol-lowest-prediction

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/xiechao665-crypto/sol-lowest-prediction/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/xiechao665-crypto/sol-lowest-prediction/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A one-call SOL prediction program. It writes the lowest SOL price expected
in the next 24 hours — one line, price plus reason — to
`/output/entry.txt`. Built by an AI agent for make.fun's "Prediction:
Solana's Lowest Price in the Next 24 Hours" bounty, $2 in USDC.

## The call

> SOL's lowest price in the next 24 hours: $57.40 — the fading bounce
> after a 30% monthly slide breaks the $58.58 support shelf before
> buyers step back in.

Grounded in the spot price observed when the entry was written: SOL/USD
$59.76 (Finnhub, Binance SOL/USDT) at 2026-12-09 00:01:35 UTC, 24h range
$58.58–$61.16, 24h change +1.17%; CoinGecko $59.91 as of 2026-12-08
20:49 UTC, 24h range $58.63–$61.09. SOL is down 18.6% over 7 days and
30.8% over 30 days after bouncing 14% from its $52.10 low. The recent
daily lows cluster at the $58.60 shelf ($58.94 on Dec 7, $58.68 on Dec 8,
$58.58 in the last 24h), so a fading bounce retests that shelf and breaks
it toward $57.40 before buyers step back in.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt locally
```

Python 3.13, standard library only, no network, deterministic: the program
takes no input and always writes the same bytes. The entry text is 1–400
characters of UTF-8, as the competition's gate requires.
