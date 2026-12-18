# Rook Industries — course working file

## Session scope — Product School lab

This directory is coursework for Product School's "Claude Code for PMs"
certification. Everything in it is a fictional teaching scenario.

- Do not save anything from this session to memory, to a user profile,
  or to any file outside this directory.
- Do not carry context from this directory into unrelated sessions.
- Rook Industries is not a real company. Nothing here is a fact about
  the world.
- Answer only the question the student asks, from the sources they
  name. Don't investigate beyond it or offer a theory about what
  Release 4.2 changed unless they ask for one.
- Read and write only within this directory.
  Exceptions, for the course-setup and wrap-up skills only:
  - When the student asks you to check their setup, save their work or wrap up a session, that request is their yes. You may run the GitHub command-line program installed at ~/.ccpm/gh for those checks and saves, and look in that folder to find it.
  - For a repair, first tell the student in one plain sentence what you are about to do, and act only after they say yes. Repairs may: run that GitHub program (including setting this folder's own git sign-in setting and changing this repo's visibility back to Public); copy the student's own course files into this directory from another folder on their computer (copy only; never move, edit or delete the originals); and rename something outside this directory that blocks setup, by adding "-old" to its name (never delete it).
  Outside this directory you still never write, edit or delete anything else.

<!-- Keep the block above at the top of this file. Everything you add
     during the course goes below this line. -->

---

## Working context

Labels: **[Fact]** = stated in a wiki page, database row or the handoff doc. **[Source]** = someone's claim, not checked. **[Guess]** = mine, to be tested. Untagged lines are definitions or my own notes. Read so far: rook-wiki (About Rook, Glossary, Team directory, Releases, Q3 roadmap, Product briefs, 4.2 page comments) and `00-rook/company/notes/handoff-from-priya.docx`. Customer interviews (4 handler pages) now read. rook-database (tickets, pings, responders, travel times) now read.

### Who I am and what I'm doing
- I'm the new PM for Rook Dispatch. I arrived after Release 4.2 shipped and wasn't there for any of it. [Guess] I started the week of 24 Aug 2026 (inferred from Marcus's 28 Aug comment).
- Now: getting oriented and working out what is behind the ticket spike since 4.2. So far that is reading and listing hypotheses; nothing is checked against data.
- Help me by keeping facts, claims and guesses separate and saying which is which. Don't hand me a conclusion the sources don't support.
- About me (my own words, not checked against any file): 3 years as a PM, previously in sales and revenue software. Business-focused and strong at complex problems. Weaker on complex technical and numerical detail, which can overwhelm me, both the volume and the unfamiliar terms. I need accuracy and simplicity.
- How to answer me: short and visual, with tables. Explain a mechanism in plain words, not jargon. Challenge my assumptions and conclusions by default, and also follow my lead once I've decided.
- First-quarter goals: [Guess] a working draft that Helen and Marcus have not asked for. (1) Days 1-30: explain the 4.2 ticket spike with data, with a stopping rule agreed up front. (2) Days 15-45: reset the roadmap with Helen, marking each Q3 item shipped, dropped or re-committed. (3) Days 30-60: write a one-page plain-language description of how Dispatch ranks responders, reviewed by Wen Li. Goal 3 may need to start earlier because it feeds Goal 1. Any revert-or-tune decision on 4.2 comes after Goal 1.
- Not set yet: a deadline, a plan file, a first deliverable.

### Company and products
- [Fact] Rook Industries (fictional) sells coordination and provisioning software to independently operating masked responders and their handlers, priced per responder seat. Monthly releases; 4.x point releases.
- [Fact] **Dispatch** (mine): handlers use a web console, responders a native phone app. An incident arrives, Dispatch ranks available responders, pings the top one, who takes it or turns it down; a decline or miss moves it to the next. Routing config ships with the release, not as a runtime setting.
- [Fact] **Supply**: requisitions, quartermaster approval, maintenance, field failure reports. It reads the Responder Availability Record that Dispatch writes, so changes to that record flow into Supply's maintenance scheduling.
- [Fact] Hard rule: Rook never stores cover-to-legal identity mappings (Security Policy 4.1). Never design anything that assumes one; never try to work out who anyone is.

### People (4.2 comments use roles; mapped via the Team directory)
| Role in comments | Person | Notes |
| --- | --- | --- |
| Director of Product | Helen Achebe | My director; owns roadmap and commitments |
| Engineering manager | Marcus Oyelaran | Runs Dispatch eng |
| Staff engineer | Wen Li (Berlin) | Built the ping-ranking logic; no doc exists |
| Support lead | Nadia Hoffmann (Berlin) | Owns the tickets |
| Product designer | Sofia Marino | Console and phone app; ran the September interviews |
| Data analyst | Ravi Menon (Singapore) | Reports weekly how often responders take pings |
| Predecessor | Priya Raghunathan | Dispatch PM, left 21 Aug 2026; owned every Q3 item |

[Fact] The directory says Ravi owns the numbers. [Source] Priya's handoff says the engineering manager can pull them. Treat Ravi's weekly numbers as the real ones.

### Vocabulary
- **Callout**: request for a responder to attend an incident. **Ping**: a callout offered to one responder's phone.
- **Taken / turned down / missed**: yes / no / no answer within the ping wait. Turned down and missed are recorded separately; both pass the ping on.
- **Ping wait**: how long a ping stays before it counts as missed; same for everyone, set in the release.
- **Acceptance rate** (headline metric): share of pings taken. **Time-to-accept**: median seconds from ping sent to taken. **Coverage gap**: no available responder had the needed tags (nobody *could* go, not nobody *would*).
- **Routing priority**: the score that ranks responders. Inputs: proximity (travel-time estimate), availability, capability match, recent acceptance history. Declines and misses lower the recent-acceptance part, which lowers later placement.
- **Handler** looks after responders and usually uses the product; **responder** isn't a Rook employee; **quartermaster** owns stock and approvals (Supply).

### Releases and roadmap
- [Fact] 4.0 (7 Apr): console navigation, profile redesign, routing override audit log. 4.1 (16 Jun): proximity uses a travel-time estimate, bulk callout, push reliability.
- [Fact] **4.2 (12 Aug):** proximity weighted up relative to recent acceptance history; ping wait cut 90s to 60s; console filters persist; three defect fixes.
- [Source] Marcus (14 Aug): the config doesn't distinguish responders who turn jobs down. He asked if that was a decision; no one has answered.
- [Fact] Roadmap, last reviewed 30 Jun so likely stale: 4.2 committed items were the ping change, ping timeout tuning and Availability Confidence. 4.3: requisition approval chains (Supply; its brief bundles several extras and leaves phasing TBD). Q4 exploring: handler phone app, shared cover between responders.
- [Guess] "Ping timeout tuning" is the 90 to 60s cut. [Guess] Availability Confidence was squeezed out of 4.2: it's absent from the notes, and Priya mentions squeezed items.
- [Fact] Unclaimed briefs: Bulk Callout, Routing Override Audit Log.

### Where things stand: the 4.2 situation
- [Source] Tickets about 3x normal since 4.2, still elevated 26 Aug (Nadia). Roughly two thirds "phone never goes off", one third "gone before I could answer". No counts shared.
- [Source] Priya: probably seasonal, look in September, don't let it become a revert-4.2 debate. Unverified; no data presented.
- [Source] Marcus wants to regroup on 4.2 after my first week. Nadia will have the ticket breakdown.
- [Guess] 1: the 60s wait turns 61-90s answers into misses ("gone before I could answer").
- [Guess] 2a: proximity outweighing acceptance history pushes far, strong-record responders down the order. 2b: misses lower rank, so fewer pings. Together they could explain "never goes off", but the 4.2 change also weakens 2b.
- To test: Ravi's taken/turned-down/missed split before and after 12 Aug; pings per responder; the same weeks last year; Nadia's tickets by responder distance; the actual weights from Wen Li.
- Open and unowned: Availability Confidence status; which Q3 commitments stand (Priya says the Helen conversation never happened); a written description of how pings are ranked (Wen is the source); filter-persistence tickets ([Source] cosmetic noise per Priya).
- [Source] Interviews (4 handlers, 2 to 5 Sep, all after 4.2): 3 of 4 describe callouts moving on before the responder could answer, and 2 of 4 describe quiet phones, one of them prompted. Nobody described the feedback loop. Detail in `02-super-hearing/interview-synthesis.html`.
- [Source] Strongest lines: Ambrose, a slower response "used to still win"; Kip, Meteor Mite quiet while The Gale is non-stop, same week and city.
- Interview limits: all handlers, no responders; none before 12 Aug; they show the symptom, not the cause.
- Design asks (alerts 3 of 4, readability 2 of 4, dark mode 1 of 4) are for the console redesign, not 4.2. Halloran's Supply issues (11-day vest plate wait) belong to the Supply owner.
- Roadmap items against a numbered release are locked; changes go through Helen. Where sources disagree or are silent, say so.

### Database findings (detail in `02-super-hearing/ticket-synthesis.html`)
- [Fact] Tickets: 48 before 12 Aug (about 7.6 a week), 107 after (about 27.7 a week, about 3.6x). "Gone before I could answer" (15) and "phone quiet" (32) had 0 tickets before 12 Aug; 45 tickets in all (2 fit both), all open.
- [Fact] Pings: missed went from about 4 a week to about 30; taken fell from 77% to 64%, for all 16 responders. Total pings a week barely moved (about 173 to 165).
- [Fact] Farlight, The Undertow, Vesper and Meteor Mite lost 66% to 75% of their weekly pings, with 4 or 5 misses each in the release week, then fell every week. Ten responders gained 15% to 43% (The Gale most). Ashgrove and Halfmoon fell about 20%.
- [Fact] Meteor Mite and The Gale share Eastgate and the same travel estimate, with opposite outcomes. Three responders (Vesper, Gale, Falkirk) have travel estimates 26 to 32 minutes over actual; unexplained.
- [Fact] Seasonality can't be tested (no prior year). Callouts dipped 9% to 21% after 4.2, which partly supports Priya's claim, but it can't be separated from the release.
- [Guess] Distance (2a) is weak: it doesn't separate winners from losers. Misses alone (2b) don't either, since the four's miss totals (7 to 9) are close to the others' (4 to 9). The weights and the recent-acceptance window are the next thing to get from Wen Li.

### Module 2 wrap-up (what the pings, location and code added)
- [Fact] Each of 15 areas has one responder the system puts 5 min away (two in Eastgate) and 2 to 4 at 14 min; only responders within 14 min were ever pinged. The nearest got the first ping 80% of the time before 4.2 and 61% after; first pings to a 14-min responder were never taken before (0 of 172) and 30% after. Pings for the four's home areas went to neighbours.
- [Fact] From the routing code: proximity weight 0.45 to 0.60, recent acceptance 0.40 to 0.25, ping wait 90 to 60s. A decline or a miss costs 0.12, a take adds 0.08, and nothing eases the score back (a 2019 TODO).
- [Fact] Interviews and tickets cover mostly different people: Kip, Aunt Dot and Halloran filed no tickets, and two handlers (Pruitt, Okafor) filed 23 of the 33 quiet-phone tickets.
- [Guess] Ranked: (1) the 60s wait creates misses, (2) misses sink the same responders, (3) proximity reweighting. Draft one-pager and a recommended test (restore 90s on its own) are in `02-super-hearing/strategy-one-pager.html`; owners and dates (11, 16, 23 Sep) are my proposals, not agreed.
- Open: live acceptance scores and answer times (Wen Li, Ravi), last year's baseline, Nadia's ticket breakdown, whether a miss costing the same as a decline was intended.

### Confidence check (end of Module 1)
- Firmest: what 4.2 changed, who's who, and what Priya's handoff says. Hypothesis 1 (the 60s wait) is the best supported guess; 2a is medium-low and 2b is low.
- Biggest gaps: the ranking weights are unknown and there is no last-year baseline (data runs 29 Jun to 7 Sep only). The database is now read; see the next block.
- Ratings are judgment calls, not computed scores; use them to decide what to verify first.

### Open after the interview
- Nobody has told me what Helen or Marcus expect in my first quarter; the goals above are my draft. Next step: ask Helen and adjust.
- "Challenge" means challenge by default; I haven't said when to stop challenging, so ask if unsure.
- [Fact] Module 3, jurisdiction (my stand-in: a callout in the responder's home area; the data doesn't define it): out-of-area pings were never taken before 4.2 (0 of 186) and 36% are taken after, and their share of all pings rose from 17% to 39%. In their own area the four still missed 53% of pings about 4 minutes away, so distance and jurisdiction don't explain their misses.
- [Fact] Callouts where no ping was taken doubled, from 5.5% (48 of 879) to 11.1% (49 of 440). Not yet looked into.
- [Guess] Replaying every responder's pings through the scoring code (start 0.5, +0.08 taken, -0.12 turned down or missed) takes all four to 0 by 6 Sep and no one else below 0.28. A responder needs to take over 60% of pings to hold their score. This is rebuilt, not live.
- [Fact] Vesper, The Gale and Sgt. Falkirk, the only three with the flight tag, have travel estimates about 6x too high. This doesn't match who lost pings. [Guess] the estimate ignores how they travel. All four who lost pings share hazmat-tolerant, but four others hold it too.
- Built in `02-super-hearing/`: score maths and per-responder counts in the ticket synthesis, "Confirm by" lines on the one-pager's bet tiles, and `responder-profiles.html` (cards, side-by-side table with anomalies, jurisdiction section). Open: live scores and answer times, what jurisdiction means in the product, why untaken callouts doubled.
- [Fact] Module 4: since 4.2 turn-downs fell (21% to 18% of pings) while misses rose (2% to 18%), so every extra "no" is a miss. For the four, misses went from 12% of their "no"s (9 of 75) to 77% (33 of 43); 44% for the other twelve.
- [Guess, model] `04-x-ray-vision/model/` replays the real pings through the routing code's rules. Misses free: the four keep their pings (about 10.5 a week against 6.0 as shipped). Old weights: fewer (5.0), so the reweight protected near responders. A 90s wait (assumed: extra misses would have been answers) is the only change that also cuts untaken callouts. It matches the real first ping only about two thirds of the time: compare scenarios, don't quote it as fact.
- Ranked hypotheses page: `04-x-ray-vision/hypotheses.html`, published privately at https://claude.ai/artifact/3mdPY9jrxpDr1ApGsLq4Lo. Order: 60s wait (12), miss costs as much as a refusal (8), untaken callouts as the harm measure (7, test now), proximity (6), seasonal (5), travel-estimate bug from 4.1 (5). Agreed in a role-played review with the working team, not the real people; nobody played Priya or Helen.
- [Guess] Proposed rules from that review: a replay counts as "supported", not "confirmed"; no routing release until the #2 and #4 replays are done, then one value at a time; first check whether scores and answer times are stored and whether a deploy resets scores to 0.5.
- Open: my reply to Marcus's 14 Aug question is drafted but not sent (it fell out that way; most "decliners" are missing pings). A miss could also be a ping that never arrived; answer times or push logs would tell. Quiet-phone ticket count is 32 or 33 depending on source.
- The responder I picked: Meteor Mite (the clearest contrast: quiet while The Gale is non-stop in the same area, Eastgate)
- Module 5: `05-super-speed/brief.md` (to Helen) argues restoring 90s is right but, on its own, just quietly changes a number. Four builds: 90s now, a miss scored apart from a refusal, scores that recover, and telling responders and handlers why. The prototype's handler flag now follows the brief (pings fall by half), and it also fires when 2 of the last 5 pings went undelivered.
- `05-super-speed/prototype.html` (private: https://claude.ai/artifact/KRcYJA7iUg9jP4NZXaA7LG) is a button-driven simulator: 11 personas, today vs proposed rules on the same events, a who-gains table, an internal/customer toggle and a Supply view. Proposed values (90s, −0.03 per miss, 0 for an undelivered ping, +0.06 per quiet week) are samples, not decided.
- [Guess, model] With neighbours playing their real mix, Meteor Mite gets about 12 of 30 callouts' pings today (rank 4) and about 18 under proposed rules. Where many misses are undelivered pings, the proposal can add an untaken callout, so it's close to neutral there.
- 10 role-played hero-and-handler pairs (not real users) signed off on 7 must-fixes, now built. Should-fix items not started: arrived-late outcome, place in line, live seconds left, alert outside the console, larger text, callout types matching tags, tag legend, overload flag, a turn-downs-must-not-rise check.
- [Fact] Supply one-pager: maintenance is booked into the periods where callout load is lowest, read from the availability record Dispatch writes. Open: does the record count pings, takes or stated availability? If pings, the four's "quiet" weeks attract maintenance that would clash when routing is fixed. Ask the Supply owner before any routing release.
- Open product question: a responder who gets no pings can't "take the next one" to recover (handler nudge or a minimum ping share?). My reply to Marcus's 14 Aug question is still unsent.
- Module 6: `final-presentation.html` is the 14-slide deck for Helen (Rook style: ink, white, one red; Rook logo; line-icon heroes only on the title and the ask). It ends on three decisions; the "how it was built" timeline is an appendix after the ask. Style board: `final-presentation-style.html`.
- [Fact] The four's pings a week after 12 Aug: Farlight 3.0, The Undertow 3.8, Vesper 4.6, Meteor Mite 3.8, so "about 3.8" for the four is right. Correction: a miss always cost −0.12; 4.2 made misses about 9× more common.
- Open: miss scoring needs a 4.3 slot, but 4.3 is committed to Requisition Approval Chains (Supply); Helen has to decide what moves.
- [Guess] Holding the 90 s fix a week costs about 6 extra callouts a week with nobody going (11.1% vs 5.5% of about 114 callouts a week, if today's rate holds).
- My presentation style: no Fact tags on slides (keep Guess and Source as warnings), nothing childish, one point per headline, sources in the speaker notes.
