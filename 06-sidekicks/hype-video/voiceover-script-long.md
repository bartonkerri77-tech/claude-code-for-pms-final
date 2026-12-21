# The Quiet Phone: long voiceover script (about 4 minutes)

An explainer for the Dispatch team: why I looked into this, what I found, and the four changes I recommend. About 590 words, about 4 minutes at your recorded pace (about 2.4 words a second). Each section lines up with a scene in the video; the scenes will be stretched to fit once it's recorded. A slash (/) means a short pause; a blank line between paragraphs means a longer one.

Rook Industries is a fictional course scenario.

---

### 1. Opening · two phones (about 0:00–0:24)

This video explains why some of our responders stopped getting callouts after Release 4.2, / how I worked out what was going on, / and the four changes I'd recommend we make.

Two responders cover Eastgate for the same handler, Kip. / Since August, one phone rings all the time. / The other has almost gone quiet.

### 2. Meteor Mite's pings fall (about 0:24–0:36)

The quiet one is Meteor Mite. / Before 4.2, they were getting about eleven pings a week. / By late August, about one. / Nobody told them why.

### 3. Support saw it (about 0:36–0:53)

Support noticed, though. / Tickets went from about eight a week to nearly twenty-eight, / led by two complaints we'd never had before: / "my phone never goes off," / and "the callout was gone before I could answer."

### 4. Why I looked into it (about 0:53–1:18)

I joined as the Dispatch PM just after 4.2 shipped. / The handoff I inherited said the spike was probably seasonal, / and not to let it become a debate about reverting.

That might have been right, / but nobody had checked it. / Before we argued about reverting anything, / I wanted us all looking at the same evidence.

### 5. How I researched it · six sources (about 1:18–1:45)

So I worked through six sources. / The release notes and handoff, for what changed. / Four handler interviews, for what people experienced. / A hundred and fifty-five support tickets. / Every ping over ten weeks. / The routing code. / And a model that replays the real pings under different rules.

Throughout, I kept apart what the data shows, / what someone told us, / and what I'm guessing.

### 6. What changed in 4.2 (about 1:45–2:08)

Here's what the data pointed to. / Release 4.2 cut the time a responder has to answer a ping from ninety seconds to sixty. / Anyone who used to answer in that last half-minute / now gets recorded as a miss. / Misses went from about two percent of pings to eighteen percent.

### 7. Why it stuck · the loop (about 2:08–2:28)

What made it stick is an old rule in the routing code. / A miss lowers your score exactly as much as saying no. / A lower score means fewer pings, / so fewer chances to win it back. / And nothing lets a score recover with time.

### 8. Four responders fade (about 2:28–2:45)

So four responders, Meteor Mite among them, / lost two thirds or more of their pings, / and ten others picked up the work. / Turn-downs actually went down. / Nobody is refusing more; / they're running out of time.

### 9. The four recommendations (about 2:45–3:30)

So I'm not recommending a revert. / I'm recommending four changes, released one at a time, so we can see what each one does.

One: / put the answer time back to ninety seconds, on its own. / Two: / stop scoring a miss like a refusal. A miss should cost less than a no, / and nothing at all if we can't confirm the ping arrived. / Three: / let scores recover over time, so one bad week doesn't follow someone forever. / And four: / tell people when it's happening. / The responder sees why their phone went quiet, / and the handler gets a flag when someone's pings drop by half.

### 10. The prototype · clicks 1 to 3 (about 3:30–3:47)

To show what that means, I built a prototype. / Today, Meteor Mite has sixty seconds. / Answer at seventy-five, and it's a miss, scored like a refusal. / Over their real thirty callouts, / they get twelve pings and take three.

### 11. The prototype · clicks 4 and 5 (about 3:47–4:02)

Same events, proposed rules: / now eighteen pings, nine taken. / That's one model run, not a forecast. / And Supply books maintenance into quiet weeks, / so they need to know before anything ships.

### 12. Next steps (about 4:02–4:22)

First, two checks. / Does a deploy reset everyone's scores? / And how many answers landed between sixty and ninety seconds? / If both hold, ninety seconds goes out on its own. / Two weeks later, Ravi reports back, / and we decide together: keep, tune, or stop.

### 13. Close · back on the list (about 4:22–4:29)

Same callouts. / Fairer rules. / And Meteor Mite back on the list.

---

## Notes

- **Hedges to keep:** "one model run, not a forecast", and "if both hold". They mark the parts that are a model or a proposal, not measured fact.
- **Not agreed yet:** the owners and the order of the four changes are my proposals.
- **Recording:** read one numbered section at a time with a gap between sections. That makes it easy to line each one up with its scene.
