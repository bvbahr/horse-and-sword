---
phase: execute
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
Show each of the four faults, or that it is gone, with the real client and host; then mend those that stand.

## Evidence

## Harvest
