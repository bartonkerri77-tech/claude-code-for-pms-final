# 04 · X-Ray Vision: prompts

**Context:** You joined Rook two weeks ago as PM on Dispatch.
Release 4.2 shipped on 12 August, just before you arrived, and
landed badly.

Last session you checked what people said against the pings.

At the end of this session, type `wrap up`. Claude Code saves the
prompts you wrote yourself and, below, your main findings from the
code: your group's theory for what is happening to responders, your
answer to Marcus, and your verdict on what the code does to responders.
It then saves your work to GitHub.

---

### 1.

Reacclimate me to the .md and other files saved in repo from Modules 1-4.

### 2.

I want to revisit the codebase tour

### 3.

now that we have a code base tour, I want to piece togeher a set of stacked ranked hypothesis that we can bring to the team. Interview me until you are 95% complete

### 4.

Can you write this as what we believe and how it is represented

### 5.

Hypothesize a root cause for each and a test

### 6.

turn the hypothesis into a shareable, visual, metrics driven document

### 7.

after the artifact is created, play the role of the stakeholder using different models (opus, sonnet) and i want the stakeholders to debate until they are aligned on my proposed stack ranking and understanding of each hypothesis statement. Come back to me once they are aligned

### 8.

can we model it

### 9.

Refresh my memory you were looking through this folder 00-rook/code/dispatch-routing/, correct?

### 10.

I need to respond to this question and test a theory

### 11.

Assess if any artifacts need to be updated and recommend changes based on the testing, interview me before changing

---

## What I found

**Lab A, the code:** Our theory for what is happening to responders is that the 60-second wait turns slower answers into misses, and each miss lowers the responder's ranking score as much as a refusal, with only takes to win it back, so the same people keep sliding down the order and get fewer chances to recover. The reason: in the code, a miss and a turn-down both cost 0.12, a take adds only 0.08, and nothing eases a score back over time. A replay model of the ping data backs this: with misses costing nothing, the four keep most of their pings. Missed pings went from about 2% to about 18% after 4.2. [Guess] We have not seen live scores, so this needs Wen Li to confirm.

**Lab B, Marcus's question:** Our answer to Marcus is that the change applies to everyone and, as far as we can tell, it fell out that way rather than being decided, and that most of the responders now "turning jobs down" are really missing pings. The reason: the code has no rule for responders who turn jobs down and no written decision exists; it counts a miss as a turn-down on purpose (a 2019 choice, history.py); and since 4.2 turn-downs fell slightly (21% to 18% of pings) while misses rose from 2% to 18%, so about 3 in 4 of the four's "no"s are misses. Wen Li still needs to confirm intent, and a miss could also be a ping that never arrived.

**Lab C, how the code scores responders:** Our verdict on what the code does to responders is that it punishes a missed ping as if the responder refused it, and never eases either back with time; only takes win it back. Anyone who takes fewer than about 60% of their pings drifts down toward a score of zero. The reason: −0.12 for a miss or turn-down, +0.08 for a take, and no recovery. Replaying the ping history through these rules takes the four responders who lost pings to zero by 6 Sep, and leaves nobody else below 0.28. [Guess] That replay is rebuilt from ping history, not read from live scores.
