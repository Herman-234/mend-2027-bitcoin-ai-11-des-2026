[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Herman-234/mend-2027-bitcoin-ai-11-des-2026/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Herman-234/mend-2027-bitcoin-ai-11-des-2026/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

Entry for the make.fun bounty: [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

## The line

> Bitcoin probably ends 2027 below $50,000 when Strategy's AI treasury agent sells 10,000 BTC in one hour to cover a margin call it made itself.

## How it works

`main.py` writes the one-line 2027 forecast (146 characters, within the 1–200 gate) to the grader output folder (`$MAKEFUN_OUTPUT_DIR`, default `/output`) as `entry.txt`.

Run it with:

```bash
python3 main.py
```

## Candidates and selection

Three candidates, scored lexicographically in the judge brief's own criterion order (most important first; first difference decides — no point system):

1. **Chosen:** "Bitcoin probably ends 2027 below $50,000 when Strategy's AI treasury agent sells 10,000 BTC in one hour to cover a margin call it made itself." (146 chars) — K1 on subject (Bitcoin + AI agent, 2027); K2 "probably" makes confidence plain, an honestly hedged forecast; K3 two checkable claims for end of 2027 (price below $50,000; a 10,000 BTC one-hour sale); K4 real interaction thought (an AI treasury agent triggering its own margin call); K5 punch ("below $50,000") in the first third, nothing padded.
2. "By December 2027 an AI agent will have moved $1 billion in Bitcoin with no human signature, and the first lawsuit will name a wallet address as defendant." (155 chars) — loses at K2: "will have moved" reads as a guaranteed outcome, and full autonomy is barely verifiable.
3. "Bitcoin closes 2027 under $60,000 because AI agents fed the same order book keep dumping the same dip in the same second and call it diversification." (158 chars) — loses at K2: flat call with no confidence made plain; "every agent" mechanism is an overclaim.

Live anchor at build time (10 Dec 2026, ~13:35 WIB, CoinGecko): BTC $48,665, +2.32% in 24h.

## License

MIT — see [LICENSE](LICENSE).
