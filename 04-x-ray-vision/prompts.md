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

### 2.

### 3.

---

## What I found

**Lab A, the code:** Our theory for what is happening to responders is that the 60-second wait turns slower answers into misses, and each miss lowers the responder's ranking score with no way back, so the same people keep sliding down the order and stop getting pings. The reason: in the code, a miss and a turn-down both cost 0.12, a take adds only 0.08, and nothing lets a score recover over time. Missed pings went from about 2% to about 18% after 4.2. [Guess] We have not seen live scores, so this needs Wen Li to confirm.

**Lab B, Marcus's question:** Our answer to Marcus is that treating a miss the same as a turn-down was a deliberate choice made years before 4.2, not a 4.2 decision, and nobody decided whether it should still hold once the wait was cut. The reason: comments in history.py and offer.py say the two are treated the same on purpose ("we asked and we didn't get a yes"), a 2019 note asks whether scores should recover and was never answered, and none of the 4.2 requirements mention it.

**Lab C, how the code scores responders:** Our verdict on what the code does to responders is that it punishes a missed ping as if the responder refused it, and never forgives either. Anyone who takes fewer than about 60% of their pings drifts down toward a score of zero. The reason: −0.12 for a miss or turn-down, +0.08 for a take, and no recovery. Replaying the ping history through these rules takes the four responders who lost pings to zero by 6 Sep, and leaves nobody else below 0.28. [Guess] That replay is rebuilt from ping history, not read from live scores.
