#!/usr/bin/env python3
"""The Daily Solana Research Formula - make.fun bounty
u-cukimbekk-the-daily-solana-research-formula-6210d10f.

A deterministic program (Python 3.13, standard library only) that writes the
entry (a practical daily Solana market-research + alerting workflow formula)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

No randomness, no wall clock, no network: two runs write identical bytes.
"""
import os

ENTRY = ("07:00 UTC cron runs research.py. "
         "1) PULL: CoinGecko SOL price/vol, Helius webhooks + Solana RPC top100 transfers, Birdeye DEX volume, LunarCrush sentiment, Santiment social vol. "
         "2) SCORE tokens 0-100: price vs 7d median, volume z-score, holder growth, sentiment delta. "
         "3) SIGNAL if score>=70 AND z>=2 AND >=2 sources agree; ignore <2% moves, single-source spikes. "
         "4) ALERT: Telegram urgent, 08:00 digest email; dedup token+signal in SQLite, 6h cooldown, max 3/day/token. "
         "5) FAIL-SAFE: 429 -> backoff 60s x3, RPC fallback; stale feed flagged, never alert on stale data; 2 failed runs -> PagerDuty.")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
