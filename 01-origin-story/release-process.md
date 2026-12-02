# Rook Dispatch release process (draft)

Labels: **[Fact]** = documented in the wiki or handoff. **[Guess]** = my proposal, to be agreed with Marcus and Helen. Nothing here has been approved.

## 1. What is documented today

- [Fact] Releases ship on a monthly release train; point releases carry a 4.x number.
- [Fact] Release notes are published to handlers on the morning of release.
- [Fact] Routing configuration ships inside the release. A handler can't change it at runtime, so undoing a routing change means shipping another release.
- [Fact] Roadmap items tied to a numbered release are locked. Changes go through Product (Helen).
- [Fact] Items deferred from a release are not listed in the release notes.
- [Fact] Support runs three tiers. Tickets filed from inside an active callout skip the queue.
- [Fact] No written release checklist, sign-off rule or rollback plan was found in the pages I read.

**Flag:** the monthly cadence doesn't match the dates. 4.0 shipped 7 Apr, 4.1 on 16 Jun and 4.2 on 12 Aug, gaps of about 10 and 8 weeks. Either other releases exist that I haven't seen, or "monthly" is a target.

## 2. Proposed timeline [Guess]

"T" is release day. Owners are suggestions.

| When | Step | Owner |
| --- | --- | --- |
| T minus 4 weeks | Scope locked. Each item has a priority and a user story. | PM, Helen |
| T minus 3 weeks | Baseline recorded: acceptance rate, time-to-accept, misses, turn-downs, pings per responder, ticket volume | Ravi |
| T minus 2 weeks | Behavior changes reviewed: who is affected, and does anything change for responders who turn jobs down? | PM, Wen Li |
| T minus 1 week | Support briefed on what handlers and responders will notice. Release notes drafted. | PM, Nadia |
| T minus 2 days | Go/no-go check against the exit criteria in section 3 | PM, Marcus |
| T (morning) | Ship. Notes published to handlers. | Marcus |
| T plus 1 day | Smoke check: pings delivered, no overnight pages | Marcus |
| T plus 1 week | First numbers vs baseline. Ticket themes. | Ravi, Nadia |
| T plus 2 weeks | Review: keep, tune or revert. Decision recorded. | PM, Helen |

## 3. Priority scheme [Guess]

| Priority | Meaning | Example | Release rule |
| --- | --- | --- | --- |
| P0 | Callouts can't be sent, delivered or answered | Pings not reaching phones | Fix now; may need an out-of-cycle release |
| P1 | Changes who gets pinged or how long a ping lasts | 4.2 proximity weighting; 90 to 60s ping wait | Needs a baseline, a named owner and a post-release review |
| P2 | Visible to handlers or responders, no routing effect | Console filters persist | Normal release |
| P3 | Cosmetic or internal | Capability tag ordering fix | Ship when ready |

**Rule from 4.2:** ship at most one P1 change per release, or make the two changeable independently. Two P1 changes in 4.2 can't be told apart in the data.

## 4. User stories [Guess]

| Who | Story | Done when |
| --- | --- | --- |
| Handler | As a handler, I want release notes the morning of release, in plain words, so I can tell my responders what changed. | Notes name any change to who gets pinged or how long a ping lasts |
| Responder | As a responder, I want enough time to answer a ping, so I don't lose callouts I would have taken. | Ping wait changes are announced beforehand and tracked as misses |
| Responder | As a responder, I want to keep getting pings that fit me, so my phone doesn't go quiet after a change. | Pings per responder are compared before and after |
| Support lead | As support lead, I want to know before release what will change, so I can brief my team and spot new ticket themes early. | Briefing done by T minus 1 week |
| Data analyst | As the data analyst, I want a baseline before release, so I can say what moved afterward. | Baseline stored by T minus 3 weeks |
| Engineering manager | As engineering manager, I want each behavior change documented as a decision, so I can tell a choice from an accident. | Decision note exists for every P1 item |
| Product manager | As PM, I want a keep, tune or revert decision at T plus 2 weeks, so a bad change doesn't linger. | Decision recorded with the numbers behind it |

## 5. Exit criteria for go/no-go [Guess]

- Baseline exists for every metric the release could move.
- Every P1 item has an owner, a decision note and a named review date.
- Support has been briefed.
- Rollback is understood. For routing, that means the cost and time of shipping a follow-up release.

## 6. Open questions

- Who signs off a release today, and is there a rollback plan? Ask Marcus.
- Is the cadence really monthly? Ask Helen.
- Where do the weights for routing priority live, and who can change them? Ask Wen Li.
- Does Supply need notice of changes to the Responder Availability Record before release? [Fact] Supply reads it and Dispatch writes it.
