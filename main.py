# SOL Lowest: the sharpest low call wins.
#
# A small program for make.fun's "Prediction: Solana's Lowest Price in
# the Next 24 Hours" bounty ($2 in USDC, 3 paid places). It writes one
# line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR outside the
# grader's container): a single predicted lowest SOL price in USD for
# the next 24 hours, plus a few words on why.
#
# The call is fixed at build time from the spot price observed when the
# entry was written: SOL/USD $59.76 (Finnhub, Binance SOL/USDT) at
# 2026-12-09 00:01:35 UTC, 24h range $58.58-$61.16, 24h change +1.17%;
# CoinGecko $59.91 as of 2026-12-08 20:49 UTC, 24h range $58.63-$61.09.
# SOL is down 18.6% over 7 days and 30.8% over 30 days, and bounced 14%
# from its $52.10 low. The grader's sandbox has no network, so the
# program carries the observation with it and composes the call from
# its parts; it takes no input and always writes the same bytes.
#
# Thesis: the bounce is fading after a 30% monthly slide. Sellers
# retest the $58.60 support shelf -- the cluster of recent daily lows
# ($58.94 on Dec 7, $58.68 on Dec 8, $58.58 in the last 24h) -- and
# break it toward $57.40 before buyers step back in.

import os

SPOT = 59.76        # SOL/USD observed (Finnhub/Binance), 2026-12-09 00:01:35 UTC
LOW24 = 58.58       # lowest price of the last 24 hours
PREDICTED = 57.40   # the lowest price the call commits to
HIGH24 = 61.16      # highest price of the last 24 hours


def build_call() -> str:
    """Compose the one-line call from its committed parts."""
    return (
        f"SOL's lowest price in the next 24 hours: ${PREDICTED:.2f} "
        f"-- the fading bounce after a 30% monthly slide breaks the "
        f"${LOW24:.2f} support shelf before buyers step back in."
    )


def main() -> None:
    # The call must stay internally consistent: the predicted low below
    # the last 24h low, that low below the observed spot, and the spot
    # below the 24h high. A constant edited out of order would compose
    # a call that contradicts itself, so check the order before
    # anything is written.
    assert PREDICTED < LOW24 < SPOT < HIGH24, "call levels out of order"
    text = build_call()
    # The gate: UTF-8 text of 1 to 400 characters, not only white space.
    assert 1 <= len(text) <= 400 and text.strip(), "entry text out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
