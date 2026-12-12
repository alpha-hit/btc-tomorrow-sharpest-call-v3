"""BTC Tomorrow: The Sharpest One-Line Call, FINAL ROUND 3 (make.fun, $2, free).

Outputs ONE sentence (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
an exact BTC/USD close for tomorrow, Sunday Dec 13 2026, plus the ONE
catalyst that gets it there. Deterministic, stdlib only, two runs
byte-identical.

ROUND 1 RECAP: our round-1 call ("Bitcoin closes Friday at $52,350 as
a soft November CPI smashes the $61M sell wall at $52,000") ranked 48
of 2,812, score 675106 (~67.5% win rate) -- top ~1.7%, the best round-1
rank so far. The CPI print itself came in as expected (headline -0.1%
MoM, 3.7% YoY; core +0.2% MoM, 2.9% YoY), but the Fed's unanimous
25bp hike to 4.00-4.25% with two more hikes pencilled for 2027 did
the damage instead: BTC fell 6.5% on Dec 10.

ROUND 2 RECAP: our round-2 call ("Bitcoin closes Saturday at $48,900
as Friday's options expiry releases the $44,400-$50,500 pin and the
$809M three-day ETF bid drags it back toward $49,000") ranked 1125 of
3,735, score 456303 (~45.6%) -- a sharp fall. Diagnosis: $48,900 read
too high (BTC never got near it; Saturday's tape stayed under $47,700)
and the options-expiry pin-release angle did not convince the judges.
Lesson carried forward: anchor the price near where BTC actually
trades today, and give one legible, verifiable reason -- not expiry
mechanics, not yesterday's news.

LIVE MARKET CHECK (this session, before writing the call, Dec 12):
- Finnhub snapshot 2026-12-12 00:35:48 UTC: BTC $47,281.92 (Binance
  BTC/USDT); Dec 11 candle open $46,921.02, high $47,441.16, low
  $46,211.53, close $46,801.59. CoinGlass: $46,992.6, 24h range
  $45,620.9-$47,707.7; OKX: broke above $47,000 intraday, $47,012.20.
- Friday Dec 11: BTC fell to $45,649 -- BELOW Monday's low of
  $45,868 -- before recovering to a high near $47,554-$47,619. The
  lower low is in: the shelf broke, the bounce stalled under $47,700.
- Sunday Dec 13 decides a record TENTH straight weekly loss for BTC
  (Crypto Bulletin, Dec 12) -- the weekly close is literally decided
  by Sunday's tape, a Sunday-only catalyst no earlier round could use.
- The Bitcoin difficulty adjustment is due Dec 12, estimated -6.3%.
  Fear & Greed index sits at 5 (Extreme Fear). $316M of longs were
  liquidated in the Friday flush; spot BTC ETFs took in $145.81M.
- The AI-led stock selloff wiped ~$2T off US equities; the S&P 500
  and Dow are down more than 3% for the week, so risk is still off.

THREE ORIGINAL CANDIDATE CALLS (drafted in-session, WIN METHOD):
A (157 chars): "Bitcoin closes Sunday at $46,850 as Friday's $45,649
   low breaks Monday's $45,868 shelf and the record tenth straight
   weekly loss drags it back under $47,000."
B (132 chars): "Bitcoin closes Sunday at $47,400 as the -6.3%
   difficulty adjustment and $145.8M of ETF inflows steady it above
   Friday's $45,649 low."
C (129 chars): "Bitcoin closes Sunday at $45,950 as Extreme Fear at 5
   and $316M of long liquidations push it back to retest Friday's
   $45,649 low."

WHY A WINS: most specific -- it names two exact lows ($45,649 and
$45,868), the exact $47,000 round level, and a target ($46,850)
sitting just under today's ~$47,000 tape, so the judge's checklist
hits on real levels and a price anchored to where BTC actually
trades. Freshest -- Sunday's weekly close deciding the record tenth
straight weekly loss is an event that only exists on Sunday, a
mechanism no round-1 or round-2 entry could turn on. Most surprising
twist -- it calls the tape to give back the Friday bounce and close
under $47,000 on the very day the crowd expects the weekly-loss
streak to snap. Tightest wording at 157 chars, one sentence, one
catalyst (the weekly-loss drag; the broken shelf is the mechanism
that lets it happen, not a second thesis). B is credible but the
difficulty adjustment moves hash rate, not price, and its $47,400
target is a coin flip above the tape. C is a fair bear call but Fear
& Greed is a sentiment gauge, not a driver, and a retest call just
restates Friday's action.
"""

import os

CALL = (
    "Bitcoin closes Sunday at $46,850 as Friday's $45,649 low breaks "
    "Monday's $45,868 shelf and the record tenth straight weekly loss "
    "drags it back under $47,000."
)


def main():
    # Gates mirror the competition's own scorer (UTF-8 text, 1-160
    # chars, not only whitespace) and add the brief's own
    # requirements: one sentence, one exact price, one named
    # catalyst, no hedging words.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, cap is 160"
    assert len(CALL) == 157, f"call drifted to {len(CALL)} chars, was 157"
    assert CALL.count("$") == 4, "four dollar figures expected: target, Friday low, Monday shelf, round level"
    assert "$45,649" in CALL and "$45,868" in CALL, "both exact lows missing"
    assert CALL == CALL.strip(), "leading/trailing whitespace"
    assert "\n" not in CALL, "must be a single line"
    assert CALL.endswith(".") and ". " not in CALL, "one sentence"
    assert not any(t in CALL for t in ("!", "?", ";")), "one sentence"
    assert "$46,850" in CALL, "exact price level missing"
    assert "Sunday" in CALL, "dated close missing"
    assert "weekly loss" in CALL, "named catalyst missing"
    assert not any(w in CALL.lower() for w in
                   ("could", "might", "maybe", "possibly", "either way")), \
        "hedging word found"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)
    # Read-back round trip: what the grader reads must be byte-exact.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == CALL, "read-back mismatch"
    print(CALL)


if __name__ == "__main__":
    main()
