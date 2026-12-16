# 03 · Rewind: prompts

**Context:** You joined Rook two weeks ago as PM on Dispatch.
Release 4.2 shipped on 12 August, just before you arrived, and
landed badly.

Last session you read four conversations and every support ticket
since 4.2, and found the two piles did not agree.

At the end of this session, type `wrap up`. Claude Code saves the
prompts you wrote yourself and, below, your main findings from the
numbers: the number your group would defend, what the pings and the
tickets show together, and what happened to the responder you followed.
It then saves your work to GitHub.

---

### 1.

I would like drill more into locations. It seems like when a Hero is provisioned, there is a gap between real time location and matching a hero with a call that is closest to them. Is there potentially a static location that could be causing problematic issues

### 2.

What detail do we have about the input metrics and how calculations are influencing pings, response, scoring?

### 3.

Add an area that shows background of how scores are computed and numerical details

### 4.

In the previous tables, provide a clear count the records per responder before and after 4.2 that considers location

### 5.

* Show me Different ways the numbers could be cut

### 6.

Add a Confirm BY to each of the Bet 1 tiles that explains what to do next

### 7.

Create a perspective on each responder and compare that with that of every responder. Talk to me about how we can best go about doing this and how we should visualize 
also tell me if this is something we need to leverage multiple-agents to execute on the ask once we align

### 8.

It should live as separate page, add summaries and capability tags across all 6 lenses

### 9.

This should be stakeholder agnostic right now

### 10.

in the responder profile area, can you add an additional table that shows  visualization like this so that I can spot the trends easier. Also call attention to what is anomalous

### 11.

Help me understand jurisdiction and respond time, group the data be in jurisdiction and out of jurisdiction and response time

---

## What I found

**Lab A, the pings:** The number we would defend is about 4 to about 30 missed pings a week (25 in the 44 days before 12 Aug, 110 in the 26 days after), and it came from the outcome column of the pings table in the rook-database.

**Lab B, the pings and the tickets:** The pings and the tickets point at the same four responders (Vesper, Farlight, The Undertow, Meteor Mite), but the tickets follow who files, not who is hit: Vesper and Meteor Mite lost the most pings and have no tickets, because their handlers filed none.

**Lab C, one responder:** What happened to Meteor Mite was that its pings fell from about 11 a week to 1 within three weeks of 4.2, starting with 4 misses in the release week, while The Gale, in the same area (Eastgate), the same 5 minutes away and with the same handler (Kip), gained pings; its share of first pings in Eastgate fell from 36% to 11%. No ticket names it because Kip filed none, so only the pings and Kip's interview show it.
