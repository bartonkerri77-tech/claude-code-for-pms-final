# Brief: what we'd build instead, seen from Meteor Mite's phone

**To:** Helen Achebe · **From:** Dispatch PM · **Dated:** week of 7 Sep 2026 (my working assumption for the timeline) · **Status:** draft for discussion. Nothing here is agreed with engineering. Owners and dates are my proposals.

**Click through it:** `05-super-speed/prototype.html` (private link: https://claude.ai/artifact/KRcYJA7iUg9jP4NZXaA7LG). Pick Meteor Mite, press "Play their real mix", then switch between Today and Proposed.

Labels: **[Fact]** = from the pings data, the routing code or the interviews. **[Source]** = someone's claim, not checked. **[Guess]** = my inference or the replay model. The model replays real pings through the code's rules; it matches the real first ping only about two thirds of the time, so its results are "supported", not "confirmed".

## In one minute

- **What happened:** after 4.2, a missed ping started costing a responder as much as a refusal, with no way back. Meteor Mite missed a few pings in release week and went from about 11 pings a week to about 4, while The Gale, in the same area, gained.
- **Recommendation:** hold this afternoon's one-number fix about a week for two checks, then restore the 90-second wait on its own. Follow with three changes, one per release: score a miss apart from a refusal, let scores recover, and tell people when someone is sliding.
- **Decision needed from you:** agree the hold, the order and the stopping rule below.

## The ask

Engineering can ship a one-number fix this afternoon. **My recommendation: not this afternoon.** Hold it about a week for two checks (below), then ship the 90-second wait on its own, with the rest of the plan agreed alongside it. The decision is yours: I take the 60-second wait to be the roadmap's committed 4.2 item "ping timeout tuning" (my reading; the roadmap doesn't spell it out).

## Our point of view

**Restoring the 90-second wait is right, but on its own it is the "quietly change a number" fix.** The deeper problem is that Dispatch scores a missed ping exactly like a refusal, never lets that go with time, and tells nobody it is happening. Meteor Mite's data looks like someone who still wanted work. They missed several pings in one week, and the score then treated them as unwilling. **[Fact]** the misses and the scoring. **[Guess]** that they still wanted work: we don't yet know whether those pings arrived late, arrived and were ignored, or never arrived at all. We should:

1. restore the 90-second wait, on its own, once two checks are done
2. stop scoring a miss like a refusal
3. let scores recover over time
4. show responders and handlers when someone is sliding

That answers the question in Wen Li's 2019 note.

## What happened to Meteor Mite

Meteor Mite is Kip's responder in Eastgate. The Gale is Kip's other responder, in the same area with the same travel estimate. **[Fact]**

| | Meteor Mite | The Gale |
| --- | --- | --- |
| Pings a week, before → after 12 Aug | 11.1 → **3.8** | 13.0 → **18.6** |
| Taken after 4.2 | 3 of 14 | 48 of 69 |
| Missed after 4.2 | 8 | 8 |
| Turned down after 4.2 | 3 | 13 |
| Share of first pings in Eastgate | 36% → 11% | 47% → 74% |
| Rebuilt score (the code's scoring, replayed on real pings; 1 = best) | 1.00 on 12 Aug → 0 by 6 Sep | stays 0.84 to 1.00 |

**The same number of misses, and opposite outcomes.** Meteor Mite missed 4 pings in the release week, before they had taken enough jobs to offset them. Each miss cost as much as a refusal (−0.12, against +0.08 for a take). **[Fact]** the counts and the scoring. **[Guess]** what followed, from the rebuilt score: their score fell, so they got fewer pings, which meant fewer chances to take one and recover. By September they got about one ping a week. The Gale's misses fell between steady takes, so they kept their place.

**Nobody saw it happen.** Meteor Mite has no tickets: Kip filed none and only raised it when interviewed. **[Source]** Kip: Meteor Mite quiet while The Gale is non-stop. Nothing we've seen in the code or the interviews suggests Meteor Mite was told anything **[Guess]**. Limits: one handler's account, and no responders interviewed.

## Why this is happening (what the work so far shows)

| Finding | Where it comes from | Label |
| --- | --- | --- |
| A miss costs the same as a refusal, and only takes win the score back; nothing eases it back with time | Routing code (`history.py`) | Fact |
| Nobody is refusing more. Turn-downs fell (21% → 18% of pings), and every extra "no" since 4.2 is a miss (2% → 18%). For the four who lost pings, 3 in 4 "no"s are misses. | Pings data | Fact |
| With misses free, the four keep more of their pings (about 10.5 pings a week each on average, against 6.0 as shipped). The pre-4.2 weights would have given them fewer (5.0). | Replay model | Guess, supported |
| A 90s wait is the only modelled change that also cuts callouts nobody takes. In the model's own terms: 7.3% as shipped → 1.1 to 3.4%. (The model's 7.3% isn't the real 11.1%; compare scenarios, don't quote it as the real rate.) | Replay model, assuming extra misses would have been answers | Guess, supported |
| A miss might be a ping that never reached the phone. The code can't tell. | Code (push step is a placeholder), "phone never goes off" tickets | Guess |

**Not ruled out:** a seasonal dip (no last-year data to test it; callouts fell 9 to 21% after 4.2) and the travel-estimate problem from 4.1. Neither explains why Meteor Mite and The Gale, in the same area, went opposite ways. Both are still untested.

## Two checks before anything ships

The 90-second change, and #2 and #3, all depend on how scores are stored. My own rule from the hypotheses review was that no routing change ships until the miss-cost and proximity replays are done. The model has now run both, but only on rebuilt scores. So:

| Check | Why it matters | Owner (proposed) | By (proposed) |
| --- | --- | --- | --- |
| Are live scores and answer times stored, and does a deploy reset scores to 0.5? | If a deploy resets scores, shipping 90s alone also wipes the four's low scores: two changes, not one. And without answer times we can't tell "too slow" from "never arrived". | Wen Li, Marcus | Fri 11 Sep |
| How many answers landed between 61 and 90 seconds since 12 Aug? | Tells us how much the 90s wait alone would recover | Ravi | Wed 16 Sep |

## What we'd build instead

| # | What we'd build | What Meteor Mite would experience | Depends on | Owner (proposed) | When (proposed) |
| --- | --- | --- | --- | --- | --- |
| 1 | **Put the wait back to 90s, on its own** | Time to answer again. Fewer pings vanish mid-reach. | Both checks above | Marcus | Ship after 16 Sep, if the checks hold |
| 2 | **Score a miss separately from a refusal.** A miss costs less than a "no", and nothing if we can't confirm the ping reached the phone. | A slow week doesn't mark them as unwilling | Live scores stored; **delivery receipts, not built yet** (the "costs nothing" part waits for them) | Wen Li | 4.3, the monthly release after #1 |
| 3 | **Let scores recover with time**, easing back toward neutral | A bad week fades instead of sticking for good | Live scores stored | Wen Li | 4.4 |
| 4 | **Tell people when someone is sliding.** The responder sees why and the way back, without naming anyone else. The handler console flags anyone whose pings fall by half against their usual. | They know why the phone went quiet and what to do. Kip gets a flag instead of noticing by chance. | Design time | Sofia Marino | Prototype exists; design review by Wed 23 Sep; build after #3 |

One routing change per release, in that order, so we can see what each one does. This pacing is my proposal (it came out of a role-played review, not an agreement with engineering).

**Who gives something up.** Responders who gained pings after 4.2 (The Gale and nine others, up 15 to 43%) would give some back as the four recover. That is work rebalancing, not a penalty. **Supply is affected too:** it books maintenance into periods where a responder's callout load looks lowest, reading the availability record Dispatch writes **[Fact]**, rook-wiki "Rook Supply" page. If that record counts pings, the four's "quiet" weeks may have pulled maintenance in, and it would clash when their pings come back **[Guess]**. Owner (proposed): me, to brief the Supply owner by Wed 16 Sep, before #1 ships.

**What we would not do:**
- **Revert all of 4.2.** The replay suggests the pre-4.2 weights would give these responders fewer pings, not more (supported, not confirmed).
- **Quietly change the number and call it handled.** That's the outcome you asked to avoid.

## How we'd know it worked, and when to stop

| Measure | Before 4.2 | Now | Target |
| --- | --- | --- | --- |
| Callouts nobody took (the harm users feel) | 5.5% (48 of 879) | 11.1% (49 of 440) | back near the pre-4.2 5.5% |
| Missed pings, share of all pings | 2% | 18% | back near 2 to 5% |
| Meteor Mite and the other three: pings a week, average each | about 12 | about 3.8 | back near 11 to 12 |
| Turn-downs, share of all pings | 21% | 18% | no rise (checks that easing scores doesn't reward refusers) |

**Stopping rule (proposed, to agree with you and Marcus before #1 ships):** two weeks after each change, Ravi reports these four numbers.
- **Keep:** untaken callouts and misses both fall.
- **Tune:** misses fall but untaken callouts don't.
- **Stop and revert that change:** turn-downs rise more than 2 points, or untaken callouts get worse.

## Risks and open questions

- **The counter-argument in Wen's 2019 note:** if someone has really stopped taking work, maybe that should stick. Scoring misses separately and keeping refusals as they are answers most of it.
- **"Too slow" vs "never arrived" is unknown** until answer times or push logs are checked.
- **A responder with no pings can't take one to recover.** #3 helps, but slowly. We may need a handler nudge or a minimum share of pings. This is open.

## Left out on purpose

- Proximity weights (the replay suggests the 4.2 weights helped the four)
- The travel-estimate bug from 4.1
- The seasonal check (can't be tested without last year's data)
- The console requests from the interviews (dark mode, readability, sounds)
- Supply requisition issues (the maintenance link above stays in)

These are tracked separately on the hypotheses page.

**Sources:** `04-x-ray-vision/hypotheses.html`, `04-x-ray-vision/code-tour.html`, `04-x-ray-vision/model/`, `02-super-hearing/ticket-synthesis.html`, `02-super-hearing/responder-profiles.html`, `02-super-hearing/interview-synthesis.html`, `00-rook/code/dispatch-routing/`, rook-wiki "Rook Supply".
