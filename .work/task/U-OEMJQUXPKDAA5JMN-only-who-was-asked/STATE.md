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
All of PLAN's steps are built and reviewed (gpc21:/opt/coding/share/horse-and-sword/only-who-was-asked/reviews/, last-review-r1.md): what the review of the wire left open is closed; one new finding of high weight and four of medium are being mended. Then one check of the mends, GitHub's Windows run, landing and the harvest. How long a silent player's seat is kept is asked on gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-31-start-screen/start-screen.ask.json (`seat-kept`); five minutes until it is answered.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Steps 1 to 4, `8ec5423a` to `b72a1c5d`, main `7fece2bd` merged in: `mise run check` passes, `net:hash` is the same as before the seal at 1 and 4 threads, no datagram over 1200 bytes. Each new test was seen to fail with the fault it is there for.
- A player whose seat went to another is told: `test_a_client_told_that_its_place_is_anothers_says_nothing_more`, `test_of_two_clients_with_one_key_the_older_one_is_told_that_its_place_is_taken`.
- The seal's cost on deb19 (`a9b5f881`), five runs at a load of 0.30 or less, all within: the dearest second 7.6 ms, at worst 8.5 of 10; a turn of forged commands 2.0 ms, at worst 2.1 of 3.3; a turn of forged joins 0.07 ms, at worst 0.16.
- What the seal adds on the wire, five runs each by turns with main: 1.8 % with eight players, 2.6 % with five, against the plan's 2 %. **With five it does not hold:** a datagram is then about 690 bytes long and the plan reckoned with full ones. The criterion speaks of eight, and five load the host's line less.
- A stranger who reads, repeats, alters and relays all the traffic of an evening, and forges and leaves for others: no seat, order or run changed, and no player without news for more than 13 ms longer than without the stranger. An address that has not proved itself gets at most 0.85 of what it sent.
- Floods up to 50,000 datagrams a second: no tick late, no seat lapsed. **One bound does not hold:** with false seals under a player's own address a command went unheard for 301 to 308 ms in three of the four runs kept, where 250 was wanted. Unhashed ones of the same length do the same (242 to 367), and so does main (200 to 399), while the socket drops what it has no room for. The review agrees to leave it to the backlog; a quiet host was not tried.
- A join takes as long as main's (70.6 against 70.5 ms, and 271.1 against 270.7 at 100 ms round trip); after a change of port the news is back within 542 ms, where 620 are allowed; back from a save within 398 ms, and after 8 s away within 192; the older of two windows is told after 460 ms.
- All of this on gpc21 over the loopback, at a load of 7 to 36. The bounds, tools and outputs: gpc21:/scratch/agent1/horse-and-sword/scratch/only-who-was-asked/.
- `0ee743f0`, main merged in: `mise run check`, `save:resume`, `net:hash` (unchanged), `net:udp` and `smoke` pass. `check:traps`: the test of a save's parity over threads goes over its 10 s beside other work and passes alone (B-FUBQH7QL2ALPE5BL).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: every datagram is sealed under the battle's code, one run of the host and one run of the client; a host answers only joins, and a cookie seats once (changes D-ZL3OJD4D4VSXN474 and D-UMJTEI2HUZCMKOKL)
- [ ] decision: a host that started again and its players begin anew together; a client joins through every silence, and an unsigned refusal is only a hint (changes D-X7UDGXGBNMTM4BTB)
- [ ] decision: a code is asked for only by a host opened to the internet, and one that is not hears its home alone
- [ ] decision: the join's content digest need not resist forgery (settles D-BJRFY5OY2O774ZOM)
- [ ] learning: pomar's `std/hash` has SipHash-2-4 over bytes; std's flag library repeats an unknown flag's name in its error, so a value pasted without its blank is shown
- [ ] learning: pomar's standard output is buffered into a pipe or a file until an `eprintln` empties it (bears on L-GDSGKC43TNDNTCXZ)
- [ ] learning: pomar: a `return` inside a block that goes through nested inline functions can skip the use of an `own` value in the middle one, and the compiler says nothing (try it by itself before it is recorded)
- [ ] process: a step that changes a smoke script runs `dev/smoke_run_test.py` too
- [ ] learning: whoever answers unproven traffic with a cookie lets a third party relay it (RFC 9000 §9.3.3)
- [ ] backlog: a command to renew a battle's code; key files of battles long over are never cleared; the code is in the shell's history and the process list of a friend who types the line, until B-GXOPPJMY5OJFB2AY
- [ ] backlog: a larger receive buffer for the host, so that a flood pushes out fewer commands
- [ ] backlog: a code's file that somebody restored with looser rights is used as it is; the wait of a kept seat runs on while the host stands still, and no test says that it is meant
- [ ] learning: `pomar check` passes a file that lacks an import which a test file beside it has; only a build shows it
- [ ] backlog: a player who sat down after the last save reads that their place is gone when the host crashed and went on from it
- [ ] records that still name the two consumed backlog ids: D-LJ5O5VU4TKOGTEES, D-ZL3OJD4D4VSXN474, D-BJRFY5OY2O774ZOM, B-665L75EVPCBA3PMO, B-GXOPPJMY5OJFB2AY and the state of U-5PVN43U2HC7HESMF
