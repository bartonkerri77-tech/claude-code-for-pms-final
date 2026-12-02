# Rook Industries — course working file

## Session scope — Product School lab

This directory is coursework for Product School's "Claude Code for PMs"
certification. Everything in it is a fictional teaching scenario.

- Do not save anything from this session to memory, to a user profile,
  or to any file outside this directory.
- Do not carry context from this directory into unrelated sessions.
- Rook Industries is not a real company. Nothing here is a fact about
  the world.
- Answer only the question the student asks, from the sources they
  name. Don't investigate beyond it or offer a theory about what
  Release 4.2 changed unless they ask for one.
- Read and write only within this directory.
  Exceptions, for the course-setup and wrap-up skills only:
  - When the student asks you to check their setup, save their work or wrap up a session, that request is their yes. You may run the GitHub command-line program installed at ~/.ccpm/gh for those checks and saves, and look in that folder to find it.
  - For a repair, first tell the student in one plain sentence what you are about to do, and act only after they say yes. Repairs may: run that GitHub program (including setting this folder's own git sign-in setting and changing this repo's visibility back to Public); copy the student's own course files into this directory from another folder on their computer (copy only; never move, edit or delete the originals); and rename something outside this directory that blocks setup, by adding "-old" to its name (never delete it).
  Outside this directory you still never write, edit or delete anything else.

<!-- Keep the block above at the top of this file. Everything you add
     during the course goes below this line. -->

---

## Working context

Sources: rook-wiki (About Rook, Glossary, Team directory, Releases, Q3 roadmap, Product briefs, 4.2 release page comments) and Priya's handoff doc (`00-rook/company/notes/handoff-from-priya.docx`). I am the new PM for Rook Dispatch (started the week of 24 Aug 2026).

### Company and products
Rook Industries (fictional) sells coordination and provisioning software to independently operating masked responders and their handlers, per responder seat. Ships monthly; 4.x point releases. HQ Site Aleph; offices in Berlin, Singapore, Cornwall.
- **Rook Dispatch** (mine): handlers use a web console; responders use a native phone app. Flow: incident arrives, Dispatch ranks available responders (routing priority), pings the top one, they take it or turn it down, a decline or miss moves it to the next. Routing config ships with the release; handlers can't change it at runtime.
- **Rook Supply**: requisitions, quartermaster approval, maintenance, field failure reports. It reads the Responder Availability Record that Dispatch writes, so Dispatch changes to that record flow into Supply maintenance scheduling.
- **Hard rule:** Rook never stores cover-to-legal identity mappings. Security Policy 4.1. Never design anything that assumes one, and never try to work out who anyone is.

### People (wiki comments use roles; mapped via Team directory)
| Role in comments | Person | Notes |
| --- | --- | --- |
| Director of Product | Helen Achebe (Site Aleph) | My director; owns roadmap and commitments |
| Engineering manager | Marcus Oyelaran (Site Aleph) | Runs Dispatch eng; "start here if unsure" |
| Staff engineer | Wen Li (Berlin) | Built the ping-ranking logic; no doc exists |
| Support lead | Nadia Hoffmann (Berlin) | Owns the tickets; Priya suggested a standing 15 min |
| Product designer | Sofia Marino (Site Aleph) | Console and phone app; ran the September interviews |
| Data analyst | Ravi Menon (Singapore) | Reports weekly how often responders take pings |
| (predecessor) | Priya Raghunathan | Dispatch PM, left 21 Aug 2026; owner of every Q3 roadmap item |

Note: Priya's handoff says the engineering manager can pull numbers; the directory says Ravi owns them. The real weekly numbers are Ravi's.

### Vocabulary
- **Callout**: request for a responder to attend an incident. **Ping**: a callout offered to one responder's phone.
- **Taken / turned down / missed**: yes / no / no answer within the ping wait. Turned down and missed are recorded separately; both pass the ping on.
- **Ping wait**: how long a ping stays before counting as missed; same for everyone, set in the release.
- **Acceptance rate** (headline metric): share of pings taken. **Time-to-accept**: median seconds, ping sent to taken. **Coverage gap**: no available responder had the needed capability tags (nobody *could* go, distinct from nobody *would*).
- **Routing priority**: score ranking responders. Inputs: proximity (travel-time estimate), availability, capability match, recent acceptance history. Declines and misses lower the recent-acceptance part, which lowers later placement.
- **Handler / responder / quartermaster / cover identity**: handler looks after responders and is usually who uses the product; responder is not an employee; quartermaster owns stock and approvals (Supply). **Mutual aid**: cross-area cover, unsupported, on the Q4 exploration list.

### Release history
- **4.0** (7 Apr): console navigation, responder profile redesign, routing override audit log.
- **4.1** (16 Jun): proximity uses travel-time estimate; bulk callout; push delivery reliability.
- **4.2** (12 Aug): proximity weighted up vs recent acceptance history (applies to all responders; engineering manager asked on 14 Aug whether that was a deliberate decision and got no answer); ping wait cut 90s to 60s; console filters persist; three defect fixes.

### Roadmap (last reviewed 30 Jun, so stale)
- Committed 4.2: change to who gets pinged (shipped); ping timeout tuning (the 90 to 60s cut appears to be it); **Availability Confidence** (not in the 4.2 notes; status unconfirmed).
- Committed 4.3: requisition approval chains (Supply). Its brief bundles a second approval over $2,000 with several unrelated extras (routing around approvers, cross-site dashboard, replacing Halloran's spreadsheet) and leaves phasing TBD.
- Exploring Q4: handler phone app (brief dated 8 Sep, designer-led, unstaffed); shared cover between responders.
- Proposed briefs: Bulk Callout (Jan; scoped, "nobody's picked it up"), Routing Override Audit Log (Mar; small, ready once profile redesign wraps).

### Where things stand: the 4.2 situation
- Since 4.2, callout tickets run about 3x normal (Nadia, 18 Aug) and stayed elevated through 26 Aug, neither worse nor better. Split is roughly two thirds "phone never goes off" and one third "gone before I could answer". Nadia can explain the second (60s wait) but not the first.
- Priya's view (19 Aug and handoff): probably seasonal (August is always soft), look at September first, and don't let this become a revert-4.2 debate. This is her read, not a finding; no numbers have been presented yet.
- Marcus (28 Aug) wants to regroup on the 4.2 picture after my first week without handing me a conclusion. Nadia will have the ticket breakdown ready.
- Open and unowned: Availability Confidence status; which Q3 commitments still stand (Priya says that conversation with Helen never happened); a written description of how pings are ranked (Priya: "please write it", Wen is the source); the filter-persistence tickets (cosmetic noise per Priya).
- Dispatch console and mobile are described as stable; routing is where the risk is.

### Working notes
Treat roadmap items against a numbered release as locked; changes go through Product (Helen). Where sources disagree or are silent, say so rather than fill the gap.

### Added at Module 1 wrap-up
- Working hypotheses for the 4.2 ticket spike (unverified, no data checked): (1) the 60s ping wait turns 61-90s answers into misses ("gone before I could answer", about a third of tickets); (2a) proximity outweighing acceptance history reorders far, strong-record responders down; (2b) a miss lowers recent-acceptance score, which lowers rank, so fewer pings. 2a and 2b together ("never goes off", about two thirds) pull against each other.
- Tests named: Ravi's taken/turned-down/missed split before and after 12 Aug; pings per responder; same weeks last year for seasonality; Nadia's ticket breakdown by responder distance; Wen Li on the actual weights.
- Sources disagree on who owns the numbers (handoff says Marcus, directory says Ravi). The wiki states 4.1's 90s ping wait only indirectly, through the 4.2 notes.
- Still open: Availability Confidence status, which Q3 commitments stand, and the unwritten description of how pings are ranked.
