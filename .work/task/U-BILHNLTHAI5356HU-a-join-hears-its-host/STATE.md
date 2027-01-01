---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - Each of the four faults is either shown by a run of today's game, or shown to be gone
  - A player refused when joining again during a battle reads why
  - A join that never gets a whole first snapshot ends or says so
  - A player who still joins keeps their soldier for as long as they hear the host and are heard
  - The line about a silent host does not lie over the last rows of the controls card in the first 12 s
  - An independent review leaves nothing at medium or above, and mise run check, smoke and GitHub's Windows run pass
---

# task/a-join-hears-its-host

## Purpose
Most of what can go wrong with a join is told to the player since U-5PVN43U2HC7HESMF, but not all. Whoever joins a friend over the internet for the first time meets just these cases, and sits before a game that says nothing, or the wrong thing.

## Scope
In: what the client tells and does when it joins, joins again or waits for the first snapshot, and how the host counts the silence of a player who is still joining (`client/served.pmr`, `client/main.pmr`, `core/net/seating.pmr`, `core/net/serve.pmr`).
Out: new words: what is said uses the words the game has, as the wording waits for the owner (U-5PVN43U2HC7HESMF, U-3BKRM5JP4FZYRD4R). How long an absent player's place is kept (B-G3PEQKOIY42HTHXI).

## Context & constraints
- From B-74CJU2CRP32MCQLY, written from reviews of U-5PVN43U2HC7HESMF on 2026-12-31. The joins have changed much since (code for a battle opened to the internet, the start screen), so some of the four may be gone. They are shown before they are mended.
- D-SXE6KA5N5FPAX3WO: a player's word holds their seat only while they can be reached, and a join is an ask for a seat and never a player's word. What holds the seat of one who waits for the first snapshot has to agree with its reason: who hears nothing cannot play.
- D-VLJP2HYTE7DP36G7, D-X7UDGXGBNMTM4BTB, D-UMJTEI2HUZCMKOKL bear on it too.
- A host that was started anew without its save knows neither the old battle's number nor its keys, and can prove nothing to who asks under them: what the client may say of it is a hint at most.
- The branch stands on `a-host-on-windows-goes-on` (U-74SOR4OWTEEY2MDH), which changes how the client writes its lines and lands first.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Land it, then finalize.

## Evidence
What would show each fault or its absence was written before the runs: gpc21:/opt/coding/share/horse-and-sword/joins/trials/claim.txt, with the scripts beside it. Real client and host of a release build, a relay between them.
- Refused on joining again: gone. All six refusals reach the player, the sealed ones as a message with that case's words, the others as "does not let you in now" without ending the battle; a run nobody watches ends and names the refusal.
- A first snapshot that never comes whole: it was so, 30 s and no word with every datagram over 600 bytes dropped. Now a message after 5 s while the client goes on trying, and a run nobody watches ends (`f9933c34`, `client/main_test.pmr#test_a_join_whose_first_snapshot_never_comes_whole_ends`). Its words are old ones; a better text is asked as `battle-not-whole` on drive-calls/2026-12-31-told-why.
- A host started anew without its save: gone, the old player has the new battle after 120 to 162 ms and reads that the place is a new one.
- The soldier of a player who waits: it was so, to the AI and back every 3 to 4 s. Now neither in 20 s, and a player who stops hearing the host still loses the soldier (`c1690e99`, `core/net/serve_test.pmr#test_a_join_said_again_holds_the_seat_only_of_who_waits_for_the_battle`).
- The silent host's line over the controls card: it was so at 720 and 768 rows, not at 1080. Now the card stands clear of it at all three (`deb33257`, pictures looked at).
- GPT 6.3 astra on the diff: nothing above low (gpc21:/opt/coding/share/horse-and-sword/joins/reviews/joins-r1.md). Of its three low ones the test that a busy machine could fail is mended (`674a9fc4`). Dropped: a window of 540 rows, where the card still meets the line, and a run nobody watches that ends just before a broken way recovers, as both are rare and cost nobody a battle.
- On `deb33257`: check, check:traps, smoke, save:resume and net:hash (tick 3600 0x38b19e54721abfb7) passed.
- With main merged in, on `c81b3c63`: check passed; check:traps 663 of 663 and GitHub's Windows run 53097729530 on `208cfa98`, after which only a test's wait and records changed.

## Harvest
- [x] decision: when a join counts as a player's word → D-OMHVQ2XRVLKRY5GX, in place of D-SXE6KA5N5FPAX3WO
- [x] backlog: a host sends a player who gets only the small datagrams more than its budget → B-TXRQMY3FUNQJB2QY
