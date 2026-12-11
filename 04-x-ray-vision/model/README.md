# Replay model of 4.2 ranking

A what-if model for the 4.2 hypotheses. It replays the real ping history
(12 Aug to 6 Sep 2026) through the scoring rules in
`00-rook/code/dispatch-routing/` and re-runs it with one thing changed at a time.
All output is **[Guess]**: model output, not live data.

Run it from this folder:

    python3 -I model.py .

## Files

- `pings.txt`: every callout from the rook-database, in time order. Format is
  `MMDD` + area letter + (responder letter, outcome) pairs. Outcome `t` = taken
  or turned down, `m` = missed.
- `bits.txt`: one character per callout, `1` if someone took it. The taker is
  always the last ping.
- `results.json`: output of the last run.

## Assumptions

- Everyone listed for an area within 14 minutes is available.
- Capability match is equal for everyone.
- Each responder answers at random, at their own observed rates for that period
  and distance (home 5 minutes, or 14 minutes away).
- For #1 (the 90s wait), a share of each responder's extra misses since 4.2
  would have been answered. This is a pure assumption; there are no answer times.

## Fit

The code's top-ranked responder matches the real first ping only 69% of the time
before 4.2 and 63% after. Something is missing, most likely who was actually
available. Compare scenarios with each other, not with the actual numbers.
