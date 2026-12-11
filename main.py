"""One Line for 2027: Bitcoin and AI.

Writes the one-line 2027 forecast to the grader output folder.

Live anchors (11 Dec 2026, news): BTC $48,604 (10 Dec); Strategy holds
853,000 BTC at $75,409 avg cost, $22.9B unrealized loss (8-K filed
Dec 7, 2026); Metaplanet warned Dec 4 it may sell 15% of its holdings
(~6,600 BTC) to fund buybacks; record $6.2B left US spot BTC ETFs in
November. The line calls 2027 down from here, honestly hedged.

CANDIDATES (3, scored lexicographically in the judge brief's criterion
order K1-K5, first difference decides, no point system):
  A (old line, 142 chars): "Bitcoin probably ends 2027 below $50,000
     when Strategy's AI treasury agent sells 10,000 BTC in one hour to
     cover a margin call it made itself." Drops at K3: the trigger is an
     invented margin call with no real dated event (fails forensic F1/F2:
     named actor + sized flow + dated event from today's news).
  B (192 chars): "Bitcoin probably ends 2027 below $50,000 after
     Strategy's AI agent, guarding 853,000 BTC bought at $75,409, sells
     10,000 coins in an hour to cover the $22.9B loss its December 7
     filing showed." Passes K1-K3 with the real Dec 7 filing anchor;
     loses at K4 to C: single-agent treasury management is the field's
     standard frame.
  C (CHOSEN, 179 chars): "Bitcoin probably ends 2027 under $30,000:
     Metaplanet's AI desk sells 6,600 BTC after its December 4 warning,
     and Strategy's agent copies the trade, dumping 10,000 BTC in one
     hour." K1 on subject (Bitcoin + AI agents, 2027); K2 "probably"
     makes confidence plain; K3 two checkable events + threshold
     (6,600-BTC sale after the Dec 4 warning; 10,000-BTC copy-dump;
     under $30,000); K4 agent-to-agent copy-trade contagion, a
     second-order interaction, not what the field says everywhere;
     K5 two-beat structure, nothing padded.
"""

import os

LINE = "Bitcoin probably ends 2027 under $30,000: Metaplanet's AI desk sells 6,600 BTC after its December 4 warning, and Strategy's agent copies the trade, dumping 10,000 BTC in one hour."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-character line to {out_path}")


if __name__ == "__main__":
    main()
