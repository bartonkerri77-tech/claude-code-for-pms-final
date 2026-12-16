# Templates for idea-to-artifact

One skeleton per artifact. Copy the shape and replace everything in `<angle brackets>`. Text in *(italics in brackets)* is a worked example from the course to show the level of detail; delete it.

- **Required** sections are checked at the gate. Keep them, even if short.
- **Optional** sections can be dropped for a small idea. Say "not needed because …" in `progress.md`.
- Keep the order. Readers learn where to look.
- Labels throughout: **[Fact]** from a named source, **[Source]** someone's claim, **[Guess]** yours or a model's.

---

## progress.md

Target: under half a page. Updated at every gate.

```markdown
# <idea name> · progress

**Folder:** <path> · **Decision-maker:** <name, role> · **Started:** <date>

| Stage | Status | Gate | Date | Notes / overrides |
| --- | --- | --- | --- | --- |
| 1 Context | done | passed | <date> | |
| 2 Data and synthesis | done | passed with 1 override | <date> | Override: <check> because <PM's reason> |
| 3 Hypotheses | in progress | | | |
| 4 Decision brief | not started | | | |
| 5 Prototype | not started / not needed | | | |

## Open questions
- <question> · owner (proposed): <name> · by: <date>
  *(Are live scores stored, and does a deploy reset them? · Wen Li · 11 Sep)*

## Skipped stages
- <stage>: <why> *(Started at the brief: brief already existed)*
```

---

## context.md (Stage 1)

Target: one page. All sections required.

```markdown
# <idea name> · context

## The problem, in one line
<what is going wrong or what could be better, and for whom>
*(Since Release 4.2, some responders' phones went quiet and tickets rose about 3.6x.)*

## Decision this leads to
<the decision> · **Decided by:** <name, role> · **By:** <date or trigger>
*(Keep, tune or revert the 4.2 routing change · Helen Achebe, Director of Product · after the day-30 check)*

## Audience and how they read
| Reader | Wants | Reads best as |
| --- | --- | --- |
| <name, role> | <what they need from this> | <e.g. short, tables, a click-through> |

## What I already believe
| Belief | Label | Where it comes from |
| --- | --- | --- |
| <belief> | Fact / Source / Guess | <source or "my hunch"> |
*(It's seasonal · Source · Priya's handoff, no data shown)*

## Sources
- **Use:** <list each one>
- **Off limits:** <list, or "none">

## Constraints and scope
- **Constraints:** <policy, commitments, dates>
- **Out of scope:** <what we will not look at, and where it's tracked>

## Stopping rule
<what evidence would settle it, and when we stop looking even if it doesn't>
*(Stop when the answer-time data either shows 61–90s answers or rules them out, or by day 30, whichever is first.)*
```

---

## synthesis.md (Stage 2)

Target: one to two pages. Required: summary, one block per source, cross-source table, limits.

```markdown
# <idea name> · synthesis

## In three lines
1. <strongest finding, with a number and its source>
2. <second>
3. <what we still don't know>

## Source by source
### <source name> (<what it is, how many items, date range>)
| Finding | Number | Basis | Label |
| --- | --- | --- | --- |
| <finding> | <n> | <per week / share of / out of N> | Fact |
*(Tickets after 4.2 · 27.7 a week · 107 over 27 days, against 7.6 a week before · Fact)*

**What this doesn't show:** <gaps: who's missing, what it can't tell apart>
*(Only handlers were interviewed, no responders, and all after 12 Aug.)*

<repeat per source>

## Across the sources
| Theme | Source A | Source B | Agree? |
| --- | --- | --- | --- |
| <theme> | <what it says> | <what it says> | yes / no / silent |

## Symptom vs cause
- **What people report (symptom):** <…>
- **Possible causes (not yet tested):** <…>

## Limits
<sample size, missing groups, date ranges, anything that couldn't be checked>
```

---

## hypotheses.md (Stage 3)

Target: one to two pages. Required: ranked table, detail per hypothesis, rivals, harm measure. Optional: model section.

```markdown
# <idea name> · hypotheses

Scores are judgement calls out of 12 (evidence counted twice, harm, cost to test), not computed. A model result counts as "supported", never "confirmed".

## Ranked
| # | We believe | Score | Evidence (labelled) | Confirm by |
| --- | --- | --- | --- | --- |
| 1 | <one line> | <n>/12 | <one line, labelled> | <test> · <owner, proposed> · <date, proposed> |
*(1 · The 60s wait turns slow answers into misses · 12/12 · Misses 2% → 18% of pings, Fact · Count answers at 61–90s · Ravi · 16 Sep)*

## Each hypothesis
### 1. <belief>
- **How it shows up:** <evidence, labelled>
- **Root cause (plain words):** <the mechanism>
- **Test:** <what would confirm it> · **What would kill it:** <…>
- **Confirm by:** <owner, proposed> · <date, proposed>

## Rivals not ruled out
- <alternative explanation> · why it's still open *(Seasonal dip · no last-year data)*

## Harm measure
<the outcome people actually feel> · baseline <n> · now <n>
*(Callouts nobody took · 5.5% before · 11.1% now)*

## Model (optional)
- **What it replays:** <…> · **Matches reality:** <how often>
- **Scenarios compared:** <table> · *Compare scenarios with each other, not with real numbers.*

## Review (role-play, not real people)
| Reviewer | Agree with ranking? | One change |
| --- | --- | --- |
**Open disagreements:** <…> · **PM decision:** <…>
```

`hypotheses.html` is the same content as a page: a header with the question, one tile per hypothesis (rank, score bar, evidence, "Confirm by"), then rivals and the harm measure.

---

## brief.md (Stage 4)

Target: what fits on two screens. If longer, move detail into an appendix or the prototype. All sections required unless marked.

```markdown
# Brief: <what we'd do>, seen from <the person it happens to>

**To:** <decision-maker> · **From:** <PM> · **Dated:** <date> · **Status:** draft; nothing agreed; owners and dates are proposals

**Click through it:** <prototype link, or "no prototype: not needed because …">

Labels: [Fact] · [Source] · [Guess]. Model results are "supported", not "confirmed".

## In one minute
- **What happened:** <one line with the key number>
- **Recommendation:** <one line>
- **Decision needed from you:** <one line>

## The ask
<what the decision-maker asked for, and what we recommend in reply>

## Our point of view
<two to four sentences, every claim labelled, then a numbered list of what we'd do>

## What happened to <person>
| | <person> | <comparison> |
| --- | --- | --- |
| <measure, before → after> | <n → n> | <n → n> |
<two short paragraphs: what the numbers show [Fact], what we think caused it [Guess]>

## Why this is happening
| Finding | Where it comes from | Label |
| --- | --- | --- |
**Not ruled out:** <rivals>

## Checks before anything ships (optional)
| Check | Why it matters | Owner (proposed) | By (proposed) |
| --- | --- | --- | --- |

## What we'd build
| # | What | What <person> would experience | Depends on | Owner (proposed) | When (proposed) |
| --- | --- | --- | --- | --- | --- |

**Who gives something up:** <who loses out, including other teams and products downstream, framed honestly>

**What we would not do:** <options rejected, with why>

## How we'd know it worked, and when to stop
| Measure | Before | Now | Target |
| --- | --- | --- | --- |
| <harm measure first> | | | |

**Stopping rule (proposed):** <when we check> · **Keep:** <…> · **Tune:** <…> · **Stop and revert:** <…>

## Risks and open questions
- <risk or question, with who could answer it>

## Left out on purpose
- <item> (tracked in <where>)

**Sources:** <file and source list>
```

---

## prototype.html (Stage 5)

One self-contained page. Layout, top to bottom:

| Area | What goes there | Required? |
| --- | --- | --- |
| Header | One-line title and what to do ("Pick a persona, trigger events, compare rules") | Required |
| Toggles | **Today / Proposed** (same events replayed under each) · **Internal / Customer view** | Required |
| Persona picker | The people most affected first, marked; a card with their real before/after numbers [Fact] and a "Not covered here" line | Required |
| Controls | Buttons that trigger events (e.g. new request, takes it, turns it down, answers late, never answers, never arrives) plus shortcuts: play their real mix (with an assumption picker), time passes, undo, reset | Required |
| "What's new" box | Shown only in Proposed; each change with a NEW marker that also appears on screen where it applies | Required |
| Main stage | The user's screen (e.g. phone), the operator's screen (e.g. console), and how the system decides (e.g. ranking with score bars) | Required |
| Why panel | Plain-words explanation of the last event and the rules table for the current mode | Required |
| Who gains and gives back | Same events under both rules, per person, framed as rebalancing | Required |
| Downstream view | Other teams or products the change reaches (e.g. Supply), with its assumption stated | Optional |
| Stakeholder strip | What each stakeholder would see so far (e.g. Support, Data, the operator) | Optional |
| Footer: how to read it | What's Fact, Sample, Assumption, Mock; the formula; what's not covered | Required |

Rules:
- Label every sample value, assumption and mock control **where it appears**, not only in the footer.
- Start from real numbers in the synthesis and say so.
- The customer view names no other people and shows no internal notes or habits.
- No dates unless they matter to the idea.
- Check it opens with no errors, every control does something, and nothing overflows on a narrow screen.
