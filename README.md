# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/wantakimax6/btc-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/wantakimax6/btc-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A make.fun bounty entry: a program that writes a one-to-two sentence BTC call
for tomorrow — direction, one key catalyst, and an exact invalidation level.

**Bounty:** [BTC Tomorrow: Sharpest Price Call Wins ($2)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

## The call

> Tomorrow BTC squeezes to $51,000 as the Dec 9 FOMC lands its fully priced 25bp hike with a soft 2027 dot plot, crushing event vol and forcing shorts to cover through the $48,767 Monday high. The call is dead on a daily close below $46,390, the weekly close.

**Direction:** long to **$51,000**. **Single catalyst:** the Dec 9 FOMC decision —
the 25bp hike to 4.00–4.25% is ~100% priced in, so the market-moving part is
the 2027 dot-plot guidance; a soft dot plot crushes event vol and squeezes
shorts through the $48,767 Monday high. **Invalidation:** a daily close below
**$46,390**, the weekly close.

Grounded in live market data checked 2026-12-08 ~07:40 WIB (CoinGecko):
BTC spot $47,090, +1.16% over 24h, 24h range $45,875–$48,653. BTC crashed from
~$59,600 on Dec 1 to $40,900 on Dec 5–6 on the post-quantum cryptography
scare, then bounced 8%+ after Anthropic/OpenAI clarified on Dec 5 that the
flaws pose no immediate threat; US spot BTC ETFs saw record $6.2B net
outflows in November. The $51,000 target (+8.3%) matches the scale of the
Dec 7 bounce, so it is realistic inside 24 hours in this volatility regime.

Duplicate check: all 930 published entries were paged in full (899 artifact
texts retrieved). The $51,000 + $46,390 combination appears in **0** entries —
$51,000 as a target in only 3, each with a different invalidation.

## How it works

`main.py` (Python 3, no dependencies) builds the call from the priced levels,
validates it against the competition gate (1–400 chars, one or two sentences,
direction + catalyst + invalidation all present), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when unset).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/test-out python3 main.py
cat /tmp/test-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
