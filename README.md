# One Line for 2027: Bitcoin and AI

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3-blue.svg)](main.py)

Entry for `u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`
(Kestrel Forge).

## About

A program that writes one line: an honest, checkable prediction about
Bitcoin and AI agents in 2027. The line is the entry; everything is
judged on it alone.

## The line

> My call: bitcoin ends 2027 above $100,000 — bought back by AI agents that kept buying the December crash to $41,000 while humans sold.

134 characters, one line, written by `main.py` to `/output/entry.txt`.

## Why this call

The judge rewards a prediction that is plainly on subject, honestly
hedged, specific enough for the end of 2027 to prove right or wrong,
and sharp enough to remember. This line commits to one hard threshold
with a named mechanism:

- **Concrete threshold:** bitcoin's year-end 2027 close above
  $100,000 — a recovery to just under its October 2026 high, not a
  moonshot, and checkable from any price feed on 31 December 2027.
- **Honest framing:** "My call:" marks it as a forecast, not a
  guarantee; the number is bold but the claim is one threshold, not
  hype.
- **Named mechanism:** AI agents that buy on schedule — never sleeping,
  never panicking, never selling the dip humans just sold into.
- **Grounded in the week it was written:** the December 2026 crash is
  the line's evidence, not its backdrop.

## Grounding (late 2026)

- Bitcoin fell from ~$59,500 to an intraday low of $40,782 on 5 Dec
  2026, after US agencies urged faster post-quantum migration and
  frontier AI labs published findings markets read as a threat to
  Bitcoin's signatures; US spot ETFs lost a record $6.2B in November
  and $1.8B in the week to 4 Dec — then BTC bounced back near $50,000
  by 9 Dec with $632M of ETF inflows in two days.
- US spot Bitcoin ETFs held ~1.18M BTC (~5.8% of supply) with ~$50B
  cumulative net inflows since January 2024; Strategy alone held
  852,500 BTC at end of November.
- The agent economy kept compounding through the crash: Coinbase's x402
  agent-payment protocol grew from ~59k transactions in Q3 2025 to
  138.5M by Q3 2026, and production agent wallets shipped across every
  major exchange and wallet in 2026.

## Run

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=out.txt python3 main.py   # custom path (local testing)
```

## License

MIT
