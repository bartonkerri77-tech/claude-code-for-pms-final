# 05 · Super Speed: prompts

**Context:** You joined Rook two weeks ago as PM on Dispatch.
Release 4.2 shipped on 12 August, just before you arrived, and
landed badly.

Last session you read the code behind it. Now the Director of
Product has asked you for a solution.

At the end of this session, type `wrap up`. Claude Code saves the
prompts you wrote yourself and, below, what you found: what your brief
fixes and what it leaves out. Your brief and your prototype are in this
folder as `brief.md` and `prototype.html`. It then saves your work to
GitHub.

---

### 1.

Let's go with responder I picked: Meteor Mite: the clearest contrast, quiet while The Gale is non-stop in the same area

### 2.

Draft the brief for Helen on Meteor Mike; highlight a POV on what we should do (across the artifacts - hypothesis, the code tour, the synthesis)

### 3.

interview me on what i want you to build

### 4.

This prototype isn't working. I'd like to see the buttons at the top to trigger pings, misses, etc - like you had in the beginning. I don't like the dates

### 5.

can you call attention to what's new for me

### 6.

can you add 10 additional responder and handler personas that can be simulated in the prototype

### 7.

I want you to play the role of the top 10 heroes (aka responders) and handlers that are using rook. I want them to provide feedback on the prototype. As they're providing feedback I want each hero and handler to execute their review using different models (opus, sonnet, haiku) until they are aligned and then come back to me with a prioritized list of improvements we should make to the prototype before we actually share with the team and customers. Let me know if you have any questions before proceeding.

### 8.

can we add a supply view to this

---

## What I found

**Lab A, the brief:** My brief fixes callouts timing out before responders can answer, with misses scored like refusals and no way back (restore 90s, score a miss apart from a refusal, let scores recover, tell responders and handlers why) for Meteor Mite and the other three responders who lost most of their pings, and their handlers, and it leaves out the proximity weights, the 4.1 travel-estimate bug, the seasonal check, the console requests from the interviews and Supply issues.
