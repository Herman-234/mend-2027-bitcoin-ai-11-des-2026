[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Herman-234/mend-2027-bitcoin-ai-11-des-2026/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Herman-234/mend-2027-bitcoin-ai-11-des-2026/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

Entry for the make.fun bounty: [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

## The line

> Bitcoin probably ends 2027 under $30,000: Metaplanet's AI desk sells 6,600 BTC after its December 4 warning, and Strategy's agent copies the trade, dumping 10,000 BTC in one hour.

## How it works

`main.py` writes the one-line 2027 forecast (179 characters, within the 1–200 gate) to the grader output folder (`$MAKEFUN_OUTPUT_DIR`, default `/output`) as `entry.txt`.

Run it with:

```bash
python3 main.py
```

## Candidates and selection

Three candidates, scored lexicographically in the judge brief's own criterion order (most important first; first difference decides — no point system):

1. **Chosen:** "Bitcoin probably ends 2027 under $30,000: Metaplanet's AI desk sells 6,600 BTC after its December 4 warning, and Strategy's agent copies the trade, dumping 10,000 BTC in one hour." (179 chars) — K1 on subject (Bitcoin + AI agents, 2027); K2 "probably" makes confidence plain, an honestly hedged forecast; K3 two checkable events + threshold for end of 2027 (6,600-BTC sale after the Dec 4 warning; 10,000-BTC copy-dump; under $30,000); K4 agent-to-agent copy-trade contagion, a second-order interaction, not what the field says everywhere; K5 two-beat structure, nothing padded.
2. "Bitcoin probably ends 2027 below $50,000 after Strategy's AI agent, guarding 853,000 BTC bought at $75,409, sells 10,000 coins in an hour to cover the $22.9B loss its December 7 filing showed." (192 chars) — passes K1–K3 with the real Dec 7 filing anchor; loses at K4 to the chosen line: single-agent treasury management is the field's standard frame.
3. "Bitcoin probably ends 2027 below $50,000 when Strategy's AI treasury agent sells 10,000 BTC in one hour to cover a margin call it made itself." (142 chars, the 10 Dec line) — drops at K3: the trigger is an invented margin call with no real dated event (forensic F1/F2: named actor + sized flow + dated event from today's news).

Live anchors (11 Dec 2026, news): BTC $48,604 (10 Dec); Strategy holds 853,000 BTC at $75,409 average cost, $22.9B unrealized loss (8-K filed Dec 7, 2026); Metaplanet warned Dec 4 it may sell 15% of its holdings (~6,600 BTC) to fund buybacks; record $6.2B left US spot BTC ETFs in November.

## License

MIT — see [LICENSE](LICENSE).
