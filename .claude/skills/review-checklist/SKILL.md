---
name: review-checklist
description: Reviews a product brief, one-pager, proposal or synthesis against the checks this PM ran throughout Modules 1 to 5 (facts vs claims vs guesses, numbers that hold up, symptom vs cause, a measure and a stopping rule, who wins and who pays, hidden dependencies, owners and dates, scope, evidence limits, privacy, plain language, and whether it is current). Use when the student says "review this brief", "run the checklist", "check this one-pager", "is this ready to send", or names a file in a folder of briefs to review. Works on one brief or several; for several, it ranks which to send back first.
---

# Review checklist

The same check I've run on every artifact in Modules 1 to 5, written down so it runs the same way every time. It reviews a brief; it does not rewrite it.

## How to run it

1. Read the brief(s) the student names. If none are named, ask which file or folder.
2. Read only what you need to check claims: the brief itself, plus the sources it cites or that the course folder holds (`CLAUDE.md` Working context, the rook-wiki, the rook-database). Don't go looking for new findings about Release 4.2.
3. Score every check below as ✓ (passes), ⚠ (needs a fix before sending) or ✗ (send back). Each ⚠ or ✗ needs:
   - a short quote or pointer from the brief (under 15 words) as evidence,
   - one line on why it matters,
   - one line on the fix.
4. Don't invent problems to fill the table. If a check doesn't apply, mark it "n/a" and say why in a few words.
5. Write the result in the format at the bottom.

## The checks

| # | Check | Passes when | Where it came from |
| --- | --- | --- | --- |
| 1 | **Fact, claim or guess** | Every statement that matters can be traced to a source (wiki, database, code, interview, handoff) or is clearly marked as someone's claim or the author's guess. | Module 1: the [Fact] / [Source] / [Guess] labels |
| 2 | **Who said it** | Claims carry a name or role and are not dressed up as facts (e.g. "probably seasonal" stays Priya's claim until tested). | Priya's handoff, Marcus's comment |
| 3 | **Numbers hold up** | Counts match each other and the source, before/after periods are compared on the same basis (per week, share of pings), and the denominator is stated. | 32 vs 33 quiet-phone tickets; 48 vs 107 tickets over unequal windows |
| 4 | **Sources disagree or are silent** | Where sources conflict or say nothing, the brief says so instead of picking one quietly. | Ravi vs Marcus as the owner of the numbers |
| 5 | **Symptom vs cause** | The brief separates what users report from why it happens, names the cause it's betting on, and names at least one other explanation it hasn't ruled out. | Interviews show the symptom, not the cause; the seasonal and travel-estimate rivals |
| 6 | **Measure and stopping rule** | There is a metric, a baseline, a target, and a rule agreed up front for when to stop, keep, tune or revert. The harm measure is the thing users feel (e.g. untaken callouts), not only a proxy. | Goal 1's stopping rule; untaken callouts as the harm measure |
| 7 | **Who wins, who pays** | The brief shows who gains and who gives something up, including other teams and products downstream. | The Gale gives pings back; Supply reads the availability record |
| 8 | **Hidden dependencies and assumptions** | Anything the plan needs that doesn't exist yet (data, logs, a feature, a decision) is named at the point it's relied on. | Delivery receipts not built; are scores stored? does a deploy reset them? |
| 9 | **Owners and dates** | Each next step has an owner and a date, and it is clear which are agreed and which are the author's proposals. | "Owners and dates are my proposals, not yet agreed" |
| 10 | **Scope and commitments** | What's left out is listed and where it's tracked is named. Anything touching a numbered release's committed items says it goes through the Director of Product. | Left-out lists; locked roadmap items go through Helen |
| 11 | **Evidence limits** | The brief is honest about how strong its evidence is: a model or replay is "supported", not "confirmed"; role-played reviews are not real users; small or one-sided samples are called out. | Replay model, persona review, 4 handler interviews with no responders |
| 12 | **Privacy and policy** | Nothing assumes or tries to work out who a responder really is (Security Policy 4.1). Anything meant for customers doesn't name other responders or expose handlers' habits. | Security Policy 4.1; persona review privacy fix |
| 13 | **Plain language** | A busy reader can follow it in one pass: short, terms explained in plain words, one clear ask, a table where it helps. | My own working style |
| 14 | **Current** | It's dated, it reflects the latest facts, and it hasn't already shipped, been dropped or been overtaken. | Roadmap last reviewed 30 Jun; briefs for items already in 4.0 and 4.1 |

## Verdict

- **Ready**: no ✗ and at most two ⚠.
- **Send with fixes**: no ✗, three or more ⚠.
- **Send back**: any ✗.

When reviewing several briefs, rank them for "send back first": most ✗, then most ⚠, then the brief whose problems would cost most if acted on as written (wrong cause, missing harm measure, already shipped).

## Output format

Keep it short and plain, in this order:

1. **Verdict** in one line, plus the single most important fix.
2. **The table**: # · Check · ✓/⚠/✗/n/a · Evidence (quote) · Fix. Keep ✓ rows to a few words.
3. **Top three fixes**, in the order the author should make them.
4. For several briefs, a **ranking** table: Brief · ✗ · ⚠ · Verdict · Send back because…

Label anything you couldn't check (e.g. a number with no source available) as "couldn't verify" rather than passing or failing it. Rook is a fictional course scenario: keep all output inside the course folder.
