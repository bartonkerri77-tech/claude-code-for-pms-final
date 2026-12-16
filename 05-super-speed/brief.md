# Brief: what we'd build instead, seen from Meteor Mite's phone

**To:** Helen Achebe · **From:** Dispatch PM · **Status:** draft for discussion, nothing agreed with engineering yet

Labels: **[Fact]** = from the pings data, the routing code or the interviews. **[Guess]** = my inference or the replay model, not yet confirmed with live data.

## The ask

Engineering can ship a one-number fix this afternoon. You asked to see what we would build instead, from the point of view of the person it happens to, before anyone touches the code.

## Our point of view

**Restoring the 90-second wait is right, but on its own it is the "quietly change a number" fix.** The deeper problem is that Dispatch treats a missed ping as a refusal, never lets that go with time, and tells nobody it is happening. Meteor Mite didn't stop wanting work. They answered too late a few times in one week and the system quietly decided they were unwilling. We should:

1. restore the 90-second wait, on its own
2. stop counting a miss as a refusal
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
| Rebuilt score (model) | 1.00 on 12 Aug → 0 by 6 Sep | stays 0.84 to 1.00 |

**The same number of misses, and opposite outcomes.** Meteor Mite missed 4 pings in the release week, before they had taken enough jobs to offset them. Each miss cost as much as a refusal (−0.12, against +0.08 for a take). Their score fell, so they got fewer pings, which meant fewer chances to take one and recover. By September they got about one ping a week. The Gale's misses were spread out between steady takes, so they kept their place. **[Fact]** the counts. **[Guess]** the timing explanation, from the rebuilt score.

**Nobody saw it happen.** Meteor Mite has no tickets: Kip filed none, and only mentioned it when interviewed ("Meteor Mite quiet, The Gale non-stop"). Meteor Mite was never told anything. **[Fact]**

**From Meteor Mite's side, it looks like this:** the ping vanishes before they can answer, then the phone simply goes quiet. There's no message, no reason, and nothing they can do about it.

## Why this is happening (what the work so far shows)

| Finding | Where it comes from | Label |
| --- | --- | --- |
| A miss costs the same as a refusal, and only takes win the score back; nothing eases it back with time | Routing code (`history.py`), code tour | Fact |
| Nobody is refusing more. Turn-downs fell (21% → 18% of pings), and every extra "no" since 4.2 is a miss (2% → 18%). For Meteor Mite and the other three who lost pings, 3 in 4 "no"s are misses. | Pings data | Fact |
| With misses free, the four keep most of their pings (about 10.5 a week, against 6.0 as shipped). The old weights would have made it worse (5.0). | Replay model | Guess |
| A 90s wait is the only change that also cuts callouts nobody takes (7.3% → 1.1 to 3.4%) | Replay model, assuming extra misses would have been answers | Guess |
| A miss might be a ping that never reached the phone. The code can't tell. | Code (push step is a placeholder), "phone never goes off" tickets | Guess |

## What we'd build instead

| # | What we'd build | What Meteor Mite would experience | Size | When |
| --- | --- | --- | --- | --- |
| 1 | **Put the wait back to 90s, on its own** | Time to answer again. Fewer pings vanish mid-reach. | One value, one release | Now |
| 2 | **Count a miss separately from a refusal.** A miss costs less than a "no", and nothing if we can't confirm the ping reached the phone. | A slow week doesn't mark them as unwilling | Small code change plus delivery receipts | Next release |
| 3 | **Let scores recover with time**, easing back toward neutral over a few weeks | A bad week fades instead of sticking for good | Small code change | Next release |
| 4 | **Tell people when someone is sliding.** The responder sees "You missed 3 pings this week. Answering the next one puts you back in the order." The handler console flags anyone whose pings fall by half week on week. | They know why the phone went quiet and what to do. Kip gets a flag instead of noticing by chance. | Design work: phone app plus console | Prototype now, build after #1 to #3 |

**What we would not do:**
- **Revert all of 4.2.** The model says the old weights would hurt these responders more.
- **Quietly change the number and call it handled.** That's the outcome you asked to avoid.

## How we'd know it worked

| Measure | Now | Target |
| --- | --- | --- |
| Meteor Mite and the other three: pings a week | about 3.8 | back near 11 to 12 |
| Missed pings as a share of all pings | 18% | back near 2 to 5% |
| Callouts nobody took | 11.1% | back near 5.5% |
| Turn-downs, share of all pings | 18% | no rise (a check that easing scores doesn't reward refusers) |

## Risks and open questions

- **Live scores and answer times may not be stored.** Everything about scores here is rebuilt or modelled. Marcus and Wen need to check this first.
- **The counter-argument in Wen's 2019 note:** if someone has really stopped taking work, maybe that should stick. Counting misses separately and keeping refusals as they are answers most of it.
- **"Too slow" vs "never arrived" is unknown.** Push delivery logs would tell us.
- **Pace:** the team agreed one routing change per release, so #1, #2 and #3 ship separately, in that order.

## Left out on purpose

- Proximity weights (the model shows the 4.2 weights helped)
- The travel-estimate bug from 4.1
- The seasonal check
- The console requests from the interviews (dark mode, readability, sounds)
- Supply issues

These are tracked separately on the hypotheses page.

**Sources:**
- `04-x-ray-vision/hypotheses.html`
- `04-x-ray-vision/code-tour.html`
- `04-x-ray-vision/model/`
- `02-super-hearing/ticket-synthesis.html`
- `02-super-hearing/responder-profiles.html`
- `02-super-hearing/interview-synthesis.html`
- `00-rook/code/dispatch-routing/`
