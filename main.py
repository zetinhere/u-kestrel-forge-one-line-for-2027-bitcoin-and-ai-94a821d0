#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

The program's whole job is to write one line: an honest, checkable
prediction about Bitcoin and AI agents in 2027. The line is the entry;
everything is judged on it alone.
"""

import os
import sys

# The prediction. Grounded, late 2026:
# - Bitcoin crashed from ~$59,500 to an intraday low of $40,782 on
#   5 Dec 2026, after US security agencies urged faster post-quantum
#   migration and frontier AI labs published new findings markets read
#   as a threat to Bitcoin's signatures; US spot ETFs lost a record
#   $6.2B in November and $1.8B in the week to 4 Dec, yet by 9 Dec BTC
#   had bounced back near $50,000 with $632M of ETF inflows in two days.
# - The agent economy kept compounding through the crash: Coinbase's
#   x402 agent-payment protocol grew from ~59k transactions in Q3 2025
#   to 138.5M by Q3 2026, and production agent wallets shipped across
#   every major exchange and wallet in 2026.
# The call commits to one hard, checkable threshold -- bitcoin's
# year-end 2027 close above $100,000, roughly a recovery to just under
# its October 2026 high, not a new moonshot -- and names the mechanism
# that gets it there: AI agents that buy on schedule, never sleep,
# never panic, and never sell the dip humans just sold into.
PREDICTION = (
    "My call: bitcoin ends 2027 above $100,000 \u2014 "
    "bought back by AI agents that kept buying the December crash "
    "to $41,000 while humans sold."
)


def main() -> int:
    line = PREDICTION.strip()
    if not line or len(line) > 200 or "\n" in line:
        print("prediction fails the gate: must be 1-200 chars, one line",
              file=sys.stderr)
        return 1
    # Subject gate: the line must name both halves of the brief --
    # bitcoin and AI agents -- or it loses to any entry that does.
    lowered = line.lower()
    if "bitcoin" not in lowered or "ai agent" not in lowered:
        print("prediction fails the gate: must name bitcoin and AI agents",
              file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
