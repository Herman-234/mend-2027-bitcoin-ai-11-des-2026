"""One Line for 2027: Bitcoin and AI.

Writes the one-line 2027 forecast to the grader output folder.

Live anchor at build time (10 Dec 2026, ~13:35 WIB, CoinGecko):
BTC $48,665, +2.32% in 24h — the line calls 2027 flat-to-down from here,
honestly hedged rather than hyped.
"""

import os

LINE = "Bitcoin probably ends 2027 below $50,000 when Strategy's AI treasury agent sells 10,000 BTC in one hour to cover a margin call it made itself."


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
