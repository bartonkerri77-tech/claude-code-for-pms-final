# Rook Dispatch: the 4.2 ticket spike (one-page strategy, draft)

For Helen and Marcus. Facts come from the rook-database, rook-wiki and the routing code. Hypotheses are my guesses and are not yet tested. Owners and dates are my proposals, not yet agreed, and assume day 1 was 24 August.

## Two things to understand

**1. The change users are feeling (fact).** Handlers and responders feel two new things since 12 August: callouts "gone before I could answer" (15 tickets, 3 of 4 handlers interviewed) and phones that "never go off" (32 tickets, 2 of 4). Neither had a ticket before 4.2, and for the four hit hardest pings fell by about two thirds.

**2. The root of the issue (guess).** The likeliest root is the 60-second wait: it turns slower answers into misses (about 4 to about 30 a week), which explains "gone before I could answer". A miss then costs a responder's queue place like a decline, with no way back, which would explain why the same four stop getting pings; live scores from Wen Li would confirm it.

## 1. Problem, current situation

Since 4.2 shipped on 12 August, support tickets run about 3.6 times higher (27.7 a week against 7.6), driven by two complaints that had no tickets before release: callouts "gone before I could answer" and "my phone never goes off". Four responders (Farlight, The Undertow, Vesper, Meteor Mite) lost about two thirds of their pings, and all 45 ping tickets are still open. No keep, tune or revert decision has been made.

## 2. How we know: supporting data

Missed pings rose from about 4 to about 30 a week and the share of pings taken fell from 77% to 64%, while total pings stayed flat. The four responders had 59% of their pings missed after 4.2, against 14% for the other twelve, and the nearest responder's share of first pings fell from 80% to 61%. The 45 ping tickets (none before 12 August, from 12 handlers) and four handler interviews describe the same two symptoms.

## 3. What we want to do about it: hypotheses, stack ranked

Ranked by evidence: (1) the shorter 60-second wait turns slower answers into misses, and misses rose for all 16 responders (missed pings now run exactly 60 seconds, 90 before); (2) a miss counts against a responder's place in the queue just like a decline, with nothing to rebuild it, so the same responders keep sliding and get fewer pings (a score rebuilt from the ping history takes all four from 0.84 to 1.00 down to zero, and no one else below 0.28, though it is rebuilt, not live); (3) the proximity reweighting, least supported because pings now go further from home, not nearer. Recommended action: don't revert everything, and confirm 1 and 2 first. If confirmed, test restoring the 90-second wait on its own and let responders' scores recover over time.

## 4. Gaps in our understanding

We have no live queue scores, response times or answer delays, so we can't show why these four lost pings and others did. 4.2 changed the wait and the ranking weights together, so the data can't separate their effects. Interviews cover four handlers and no responders, and two handlers file 23 of the 33 quiet-phone tickets, so ticket counts overstate how many separate problems there are.

## 5. Next steps

By Fri 11 Sep: Wen Li confirms each responder's queue score before and after 12 August and whether a miss costing the same as a decline was intended, and Helen and Marcus agree a stopping rule. By Wed 16 Sep: Ravi provides how long responders take to answer (how many answer between 61 and 90 seconds) and Nadia provides her ticket breakdown. By Wed 23 Sep (day 30): decide keep, tune or revert, with any change shipped separately from the ranking weights.
