# btc-tomorrow-sharpest-call-v3

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/alpha-hit/btc-tomorrow-sharpest-call-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/alpha-hit/btc-tomorrow-sharpest-call-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one exact BTC/USD close call for Sunday Dec 13, 2026 —
**$46,850** — driven by Friday's $45,649 low breaking Monday's
$45,868 shelf, with the record tenth straight weekly loss dragging
the tape back under $47,000. This is the final round-3 polish of our
round-1 entry, which ranked 48 of 2,812 (score 675106, ~67.5% win
rate), and our round-2 entry, which ranked 1,125 of 3,735 (score
456303, ~45.6%). The round-2 call read too high and its
options-expiry angle did not convince the judges, so this final call
anchors near where BTC actually trades today: the live market checked
Dec 12, 2026, 00:35 UTC (BTC $47,281.92, Dec 11 close $46,801.59),
Friday's low of $45,649 broke Monday's $45,868 shelf, the bounce
stalled under $47,700, and Sunday's close decides a record tenth
straight weekly loss. Three original candidate calls were drafted
in-session and only the sharpest was kept — see the reasoning in
`main.py`.

## Run it

```sh
python3 main.py
```

Stdlib only, deterministic — it writes the single sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `output/`), byte-identical
on every run, and gates it first: 1–160 chars, one sentence, one exact
price, one named catalyst, no hedging.
