# What the routing code tells us about 4.2

Source: the routing code in `00-rook/code/dispatch-routing/` (config.py, routing.py, history.py, offer.py, availability.py, CHANGELOG.md), compared with the Rook wiki's 4.2 release page and the roadmap rows committed to 4.2. Labels: **[Fact]** is read in the code or wiki. **[Guess]** is an inference not yet checked against live data. A visual version of the code is in `code-tour.html`.

## 1. Are missed pings penalized like refusals?

**Yes.** The code scores a miss and a turn-down identically.

| Step | What the code does | File |
| --- | --- | --- |
| 1 | A ping times out and `offer_to` returns "missed". A refusal returns "turned down". | offer.py |
| 2 | `dispatch` checks only whether the answer was "taken". For anything else it calls `record_declined`. | offer.py |
| 3 | `record_declined` subtracts 0.12 from the recent-acceptance score, without looking at which it was. | history.py |

- **[Fact]** Two comments in the code say it is deliberate. `history.py`: "Same either way — we asked and we didn't get a yes." `offer.py`: everything downstream "treats the last two the same way."
- **[Fact]** A take adds 0.08 and a miss or turn-down subtracts 0.12. On the ranking score a miss costs 0.030 from 4.2 (0.048 before). Nothing eases a score back up over time (a 2019 TODO asks whether it should).
- **[Fact]** Before 4.2 about 2% of pings were missed. From 4.2, with a 60-second wait, about 18% are, and each one counts as a refusal. The four responders who lost most of their pings had 59% missed and about 18% turned down.
- **[Fact]** Nobody is refusing more. Turn-downs fell slightly after 4.2 (21% to 18% of pings), so every extra "no" is a miss. Misses were 10% of all "no"s before and 50% after. For the four, misses went from 12% of their "no"s (9 of 75) to 77% (33 of 43), against 44% for the other twelve. Source: pings table.
- **[Guess]** So most responders being marked down as if they turned jobs down are not answering in time. A miss could also be a ping that never reached the phone; the push step is a placeholder here, so only answer times or push logs can tell.
- **Not known:** whether treating them the same was intended. The engineering manager's 14 Aug question on the 4.2 release page is unanswered.

## 2. Does the code match the written 4.2 requirements?

**Direction yes, and the code matches the notes. The requirements are too thin to say it was built to spec.**

| Requirement | Where written | In the code? | Verdict |
| --- | --- | --- | --- |
| Weight proximity more heavily when ranking who gets pinged | Roadmap row "Change to who gets pinged" and the release page | Proximity 0.45 to 0.60, recent acceptance 0.40 to 0.25 | Matches |
| Tune how long a ping waits before it moves on | Roadmap row "Ping timeout tuning" | Wait 90 s to 60 s | Matches the release notes. The row says "tune", with no direction or target |
| Show a confidence score alongside stated availability | Roadmap row "Availability Confidence", status Committed | Not in availability.py, the changelog or the release notes | Not delivered |
| Console filters persist | Release page | Changelog says "not in this service" | Can't check here |
| Three defect fixes | Release page | Not in the routing changelog | Can't check here |

- **[Fact]** No written requirement gives a number, a target, a reason for 0.60 or 60 seconds, or a test for success. Both roadmap rows were last reviewed on 30 June.
- **[Fact]** The only stated reason is one line on the release page: "long requested by responders who cover wide areas."
- **Not specified anywhere:** whether the proximity change should apply to responders who turn jobs down, whether a miss should cost the same as a decline, and how the shorter wait should interact with the acceptance score.
- **[Fact]** The intent was to favour closer responders, yet the nearest responder got the first ping less often after 4.2 (80% to 61%). **[Guess]** the gap comes from how the wait and the score loop interact, not from a spec miss.
- **[Guess, model]** A replay of the ping data through these rules (in `model/`) says the reweight protected near responders: with the old weights, the four would have had fewer pings (about 5.0 a week, against 6.0 with the 4.2 weights). Making misses free gives them about 10.5. The model matches the real first ping only about two thirds of the time, so it is a comparison, not a measurement.

## 3. What was built but not part of the requirements

| Built in 4.2 | In the roadmap rows? | Note |
| --- | --- | --- |
| Console filters persist | No (on the release page) | Not in the routing service |
| Duplicate push, capability tag ordering and time zone fixes | No (on the release page) | Can't be checked in this repo |
| Proximity weight of 0.60 | Direction only | The amount was not specified |
| Recent acceptance cut from 0.40 to 0.25 | The roadmap row mentions only proximity. The release page says "relative to recent acceptance history". | A design choice. The config says weights only need to be relative, so raising proximity alone would also have fitted the wording. |
| Ping wait of 60 s | "Tune" only | The cut to 60 appears only in the release notes |

- **[Fact]** Nothing in the routing changelog is untraced to a written line. The unspecified parts are amounts and choices.
- **[Fact]** The 2019 behaviours (a miss costs the same as a decline, scores never ease back) were not changed in 4.2 and were never in its requirements, but the shorter wait makes them matter more.

## Limits

- Only the wiki and the code's changelog were compared. The code has no 4.2 commit history, and a fuller spec could exist outside the wiki. The README says no design document exists for the ranking logic.
- Parts of availability.py and offer.py are stubs (travel-time calculation, phone push, answer collection), so those can't be checked from the code. Scores are held in an in-memory dictionary, and whether they are saved is not visible.
- Live acceptance scores and answer times are not in the database. The staff engineer who built the code is the person to confirm intent.
