---
name: idea-to-artifact
description: Takes a product idea or problem from a first conversation to a decision brief and, if needed, a clickable prototype, through five gated stages - context interview, data and synthesis, hypotheses and tests, decision brief, prototype. Each stage ends at a gate that runs checks (reusing the review-checklist skill), shows pass/flag/fail and waits for the PM's go. Use when the PM says "take this idea to a brief", "run the idea-to-artifact flow", "start a new idea", "help me go from idea to prototype", "pick up where we left off on <idea>", or names a stage ("I already have a brief, start at the brief gate"). Works for any idea and any sources the PM names.
---

# Idea to artifact

The working method from Modules 1 to 5, as a repeatable flow. Five stages, each ending at a gate. At every gate you show the checks and **stop until the PM says go**.

## Ground rules for every stage

- **Labels.** Every statement that matters is **[Fact]** (from a named source), **[Source]** (someone's claim, unchecked) or **[Guess]** (yours or a model's). Keep them apart.
- **Only the sources the PM names.** Ask which sources to use; don't go looking beyond them. Reading the project's own notes (such as `CLAUDE.md`) and the files an artifact cites, to check its claims at a gate, is allowed. Where sources disagree or are silent, say so.
- **Plain and short.** Tables over paragraphs, terms explained in plain words, one ask at a time. Challenge the PM's assumptions by default; follow their lead once they decide.
- **Never on your own:** publish a page, commit, push or save to GitHub, or send anything to anyone. Each needs the PM to ask.
- **Privacy.** Never assume or work out a real identity behind a cover name, role or handle. Keep customer-facing material free of other people's names and habits.
- **Role-play is not research.** Any review by simulated stakeholders or users is labelled "role-play, not real people" wherever it's reported.

## Templates

Every artifact has a skeleton in `templates.md` (in this skill's folder): headings in order, table shapes, target length, which sections are required (checked at the gate) and which are optional. **Read the matching template before writing each artifact, and follow its shape.** If you drop an optional section, note why in `progress.md`. A required section missing from the template's shape is a ⚠ at the gate.

## Where things live

One folder per idea, named by the PM (for example `ideas/<short-name>/`), inside the project folder. If the PM starts from an artifact that already lives elsewhere, ask whether to put `progress.md` beside it or in a new idea folder:

| File | Stage |
| --- | --- |
| `progress.md` | Always: stage status, gate results, overrides, open questions |
| `context.md` | 1 |
| `synthesis.md` | 2 |
| `hypotheses.md` and `hypotheses.html` | 3 |
| `brief.md` | 4 |
| `prototype.html` | 5 (optional) |

## Starting or resuming

1. Ask for the idea's folder. If `progress.md` exists, read it, say in two lines where things stand, and offer to continue from the next open gate.
2. If the PM brings an existing artifact (for example a brief), offer to start at that stage's gate. Note in `progress.md` which earlier stages were skipped; their gate checks then show "not run" rather than pass. "Not run" never blocks a later gate, but list it so the PM knows what wasn't checked.
3. Otherwise start at Stage 1.

`progress.md` follows its template in `templates.md`.

## Stage 1 · Context interview

Interview the PM in rounds of up to 4 multiple-choice questions (always allow their own answer) until you can fill in every item below with confidence (about 95%):

- the problem or idea, and who it happens to
- the decision it should lead to, who makes it, and by when
- the audience for the output and how they like to read
- what the PM already believes, labelled fact, claim or guess
- which sources to use (documents, data, code, interviews) and which are off limits
- constraints (policy, commitments, dates) and what's out of scope
- a stopping rule: what evidence would settle it, and when to stop looking

Then play back what you heard in a short table and ask for an OK. Write `context.md` from its template.

**Gate 1**

| Check | Passes when |
| --- | --- |
| Goal and decision | One sentence each, confirmed by the PM |
| Audience | Named, with how they read |
| Beliefs labelled | Each starting belief is tagged fact, claim or guess |
| Sources named | The list of sources to use, and any off limits |
| Stopping rule | Stated, even if rough |
| Playback confirmed | The PM said the playback is right |

## Stage 2 · Data and synthesis

Read the named sources. Build `synthesis.md` from its template: what each source says, with counts, before/after comparisons on the same basis (per week, share of total), and a "what this doesn't show" line per source. Keep the symptom (what people report) apart from the cause (why it happens).

**Gate 2**: run review-checklist checks 1 to 5 (fact/claim/guess, who said it, numbers hold up, sources disagree or silent, symptom vs cause) on `synthesis.md`, plus:

| Check | Passes when |
| --- | --- |
| Coverage | Every named source was read, or the gap is stated |
| Limits | Sample size and who's missing are stated (e.g. only handlers, no responders) |

## Stage 3 · Hypotheses and tests

Write `hypotheses.md` from its template: a ranked list. For each:

| Field | What it holds |
| --- | --- |
| Belief | What we think is happening, in one line |
| How it shows up | The evidence, labelled |
| Root cause | The mechanism, in plain words |
| Test | What would confirm or kill it |
| Confirm by | Owner (proposed) and date (proposed) |
| Score | Evidence, harm and cost to test, as judgement calls, said so |

Name at least one rival explanation you haven't ruled out. Pick the **harm measure**: the outcome people actually feel, not only a proxy. If the PM wants it, build a small replay model; its results are "supported", never "confirmed", and it says how well it matches reality.

Build `hypotheses.html` as a visual, shareable page of the same content (publish only if asked).

**Review (light):** 3 to 5 role-played stakeholders the PM confirms, one round, all on **Sonnet** (lighter than the course-style review used in Stages 4 and 5). Each gives agree/disagree on the ranking and one change. Report agreements and open disagreements; the PM decides.

**Gate 3**

| Check | Passes when |
| --- | --- |
| Every hypothesis testable | Each has a test and a "confirm by" |
| Rival named | At least one alternative explanation is listed as untested |
| Harm measure | Chosen, with a baseline |
| Model honesty | Any model result is labelled supported, with its match rate |
| Review reported | Agreements and disagreements shown, labelled role-play |

## Stage 4 · Decision brief

Write `brief.md` for the decision-maker from its template. It must have:

- **In one minute:** what happened, the recommendation, the decision needed
- the point of view, with labels on every claim
- what we'd build or do, with **who it affects**, **what it depends on**, **owner (proposed)** and **when (proposed)**
- who wins and who pays, including other teams and products downstream
- how we'd know it worked: measures with before, now and target, plus a **stopping rule** (keep / tune / stop)
- risks and open questions, what's left out and where it's tracked
- a link to the prototype once one exists

**Review (course-style):** see "Course-style review" below, on the brief.

**Gate 4**: run the full **review-checklist** skill on `brief.md`. It must have **no ✗**: the checklist's verdict is "Ready" or "Send with fixes". Show the ⚠ and let the PM fix or override each. Then ask: **"Does this idea need a clickable prototype, or is the brief enough?"** If no, the flow ends here.

## Stage 5 · Prototype (optional)

Build `prototype.html` following the layout in its template: a single page someone can click through, showing the idea from the point of view of the person it happens to, with a before/after (today vs proposed) toggle where it helps. Rules learned in Module 5:

- Buttons that trigger events beat a fixed story; avoid dates unless they matter.
- Mark what's new in the proposed version.
- Label every sample value, assumption and mock control **where it's used**, not only in a footer.
- Show who gains and who gives something up.
- Keep an internal view and a customer view; the customer view names no other people and shows no internal notes.
- Use real numbers from the synthesis as starting points, and say so.

**Review (course-style):** see below, with users of the product as the cast.

**Gate 5**

| Check | Passes when |
| --- | --- |
| Labels in place | Samples, assumptions and mocks labelled at point of use |
| Matches the brief | Rules and values in the prototype match the brief, or the brief is updated |
| Who gains and pays | Visible in the prototype |
| Privacy | Customer view clean |
| Works | Opens with no errors; every control does something |
| Review reported | Must-fix items done or consciously deferred by the PM |

## Course-style review (Stages 4 and 5)

1. Propose a cast of **up to 10** role-played reviewers from the context (stakeholders for the brief; users for the prototype, the most affected first). The PM confirms or edits it.
2. Rotate models evenly across reviewers: **Opus, Sonnet, Haiku**.
3. Round 1: each reviews independently and returns must-fix / should-fix / nice-to-have, with evidence.
4. Before anything counts, **verify every factual claim** a reviewer makes against the sources. Drop wrong ones and say which (Haiku is most prone to these).
5. Merge into one prioritised list. Rounds 2 and 3: send the list back for agree / one blocking objection. Stop as soon as everyone agrees, **at most 3 rounds**.
6. Report: the prioritised list, who raised what, remaining disagreements, and "role-play, not real people". The PM decides what to build.

## At every gate

Show:

1. A table: Check · ✓ / ⚠ / ✗ / not run · Evidence · Fix.
2. Any overrides the PM has already made.
3. One question: **"Go to Stage N, fix first, or override?"**

Then **stop and wait**. Record the result and any override (with the PM's reason) in `progress.md`. Never move to the next stage without the PM's go.
