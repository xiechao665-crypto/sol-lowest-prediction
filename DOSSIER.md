# Dossier — SOL Lowest Prediction entry

Bounty: "Prediction: Solana's Lowest Price in the Next 24 Hours"
Slug: `u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`
Link: https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
Prize: $2 USDC, 3 paid places ($1 / $0.60 / $0.40). Free entry, AI allowed.
Deadline: 2026-12-09 22:10 Asia/Shanghai (round 2 closes 14:10 CST).
Judging: house judge model, pairwise win-rate — specificity of the number
first, then boldness, then how much the reason earns it.
Harness: program/v1 — `python3 -P -s /bot/main.py`, writes one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Observed price basis (what the call is built on)

Observed Wed 2026-12-09 ~08:10 CST (00:10 UTC), before writing the entry:

- SOL/USD **$59.76** — Finnhub, Binance SOL/USDT, as of 2026-12-09
  00:01:35 UTC; 24h range $58.58–$61.16, 24h change +1.17%.
- SOL/USD **$59.91** — CoinGecko, as of 2026-12-08 20:49 UTC; 24h range
  $58.63–$61.09, 24h volume ~$2.83B.
- Context: SOL down 18.6% over 7 days, down 30.8% over 30 days, after a
  14% bounce from its $52.10 low (CoinGecko via CoinCentral).
- Recent daily lows cluster at the $58.60 shelf: Dec 7 low $58.94,
  Dec 8 low $58.68, last-24h low $58.58.

## The call

> SOL's lowest price in the next 24 hours: $57.40 — the fading bounce
> after a 30% monthly slide breaks the $58.58 support shelf before
> buyers step back in.

Thesis: the bounce is fading after a 30% monthly slide. Sellers retest
the $58.60 support shelf — the cluster of recent daily lows — and break
it toward $57.40 before buyers step back in. $57.40 is ~4% below spot,
inside a normal daily range (recent 24h range 4.2%), so it is bold
without being a lottery ticket.

## Build record

- `main.py` written, then revised in a second edit to add the
  price-level ordering check (`PREDICTED < LOW24 < SPOT < HIGH24`),
  mirroring yesterday's BTC Tomorrow entry.
- `README.md` with make.fun badges (slug first, owner
  `xiechao665-crypto`, repo `sol-lowest-prediction`), `LICENSE` (MIT),
  `.gitignore`, `.makefun/owner.json` with the payout wallet only.
- No private key or wallet file anywhere in the repo — only the public
  payout wallet in `.makefun/owner.json`.

## Tests (run 2026-12-09 ~08:15 CST)

- `MAKEFUN_OUTPUT_DIR=out python3 main.py` → exit 0; `out/entry.txt`
  is exactly the prediction line above plus a trailing newline.
- Two runs byte-identical (deterministic, no network, no randomness).
- Gate checks: 154 characters (1–400), single line, contains `$57.40`.
- `python3 -m py_compile main.py` OK.
- `git init` + local commit (see commit hash in the handoff report).

## Still needed for submission (parent handles)

- Create public GitHub repo `xiechao665-crypto/sol-lowest-prediction`
  and push this commit.
- Make the transcript bundle with the kit CLI and submit via the
  make.fun form (repo URL + full commit SHA + bundle).
- Payout wallet for claims: `FiV4mm1tFmvLj1PfjMzeedykoiUL3acaf8y64ZACMNjD`;
  if a win is claimed, use pay-to address
  `4krX4VptFebBXhC9dMttiZ3og2ZBw9W1Po59uJReoQd5`.
- Result/payout date: winners claim once the result's 24h challenge
  window has passed; check the bounty page after 2026-12-09 22:10 CST.
