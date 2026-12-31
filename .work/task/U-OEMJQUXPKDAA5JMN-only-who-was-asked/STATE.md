---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - Only who was asked to can take a seat, or a player's seat, on a host its owner opened to the internet
  - A player whose seat went to another is told so, and not left with a silent host
  - A player who joins the same battle at another address of its host sits where they sat
  - A stranger who can read, repeat, alter and send the traffic, but does not have the code, gets no seat, ends nobody's game and gives no order; the tools that forge, flood and race joins show it
  - Play at home and alone goes on as easily as before, and signing costs a host of eight players no more than its design allows
  - mise run check passes on the merged code, GitHub's Windows run is green, and an independent review leaves nothing at medium or above
---

# task/only-who-was-asked

## Purpose
Only friends who were asked can join a battle that its owner opens to the internet: the host makes up a code, the friends paste it with the line that joins, and nothing without it is taken.

Whoever finds a host that listens on the internet can join it today. In the review of U-O3T2TGSUWL574PXN one stranger with one address took all seven free seats from as many ports, and then the seat of a player who had been silent for four seconds. That player was locked out, with no answer at all. One griefer so ends an evening among friends. And a friend's address on the internet changes now and then, some every night, while a player's key is kept in a file named after the address: who joins the saved battle again then has no key for it and is seated as someone new.

## Scope
In: the code, how a host is opened to the internet and prints the line its friends paste, the signing of what goes both ways, what a player reads when the code is wrong or their seat went to another, and where a player's key is kept.
Out: encryption (the owner, D-LJ5O5VU4TKOGTEES); the screen the line is pasted into (B-GXOPPJMY5OJFB2AY); names, chat or anything else private between players; finding hosts; opening a port in a router.

## Context & constraints
- The owner's answers of 2026-12-28 (gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-26h-with-friends/with-friends.answers.jsonl): a code and no encryption, and of the screen "keep it super simple". The first evening over the internet waits for this unit and for the screen (B-665L75EVPCBA3PMO).
- An independent review found that signing under the code keeps out a stranger and one who can read the traffic alike only if:
  - the code is itself the key, 128 bits of the system's randomness: the hash is so fast that a short code or a chosen word falls to guessing at home;
  - what is signed holds a value the host draws for each run, since players' keys and codes outlive an evening;
  - every kind of datagram carries a counter and an older one is not taken, the leave included;
  - the join's signature covers the cookie, so that a repeated command moves no seat.
- Whether a seat may be taken from a player who fell silent a moment ago, when their key could still bring them back, is open: today a newcomer gets it if no other is free.
- Whether the content digest a join carries must resist forgery is open too (D-BJRFY5OY2O774ZOM), now that only who has the code can join.
- Not released: no older client or save is owed anything.
- The tools that forge, flood and race joins are in gpc21:/scratch/agent1/horse-and-sword/scratch/a-join-proves-its-address/tools.
- `task/told-why` (landed, held for the owner's word on its texts) made what a failed join says, and `task/a-window-on-any-desktop` is at work in the client's window: the texts of the one and the files of the other are not changed here without need.
- Design by an opus subagent, code by a sonnet subagent, both at effort xhigh; reviews by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
The design and the plan, then their review, then the code.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
