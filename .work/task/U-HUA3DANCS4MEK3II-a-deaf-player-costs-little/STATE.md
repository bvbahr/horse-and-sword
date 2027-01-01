---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - What goes to a player who confirms only what comes in small datagrams stays within net.json's budget in every second, and is less once it is plain that the rest does not arrive
  - A player on a line that loses up to three datagrams in ten, or takes 200 ms there and back, has the whole battle as soon as today, at the join and after a cut
  - Once the large datagrams do arrive, such a player has the whole battle within about two seconds
  - What is rationed, and the order in which confirmations are said, have tests that fail without the change
  - An independent review leaves nothing at medium or above, and mise run check and check:traps pass on the merged code
---

# task/a-deaf-player-costs-little

## Purpose
A player whose way to the host loses every large datagram makes the host send them as much as it can, 3.6 to 4.5 Mbit/s where content allows 3.0. On a host's upload at home it is taken from the friends who do play.

## Scope
In: when a host sends a block again that the player holds no baseline of (`core/net/snapshot.pmr#is_due_block`).
Out: smaller datagrams for such a player, which would bring them into the battle at the price of another rule on the wire. Any change of the wire. What a player reads who never gets the whole battle (`battle-not-whole` on drive-calls/2026-12-31-told-why, U-5PVN43U2HC7HESMF).

## Context & constraints
- From B-TXRQMY3FUNQJB2QY. Measured in U-BILHNLTHAI5356HU with a relay that dropped every datagram over 600 bytes: the shelf's joins/trials/ (`f2.py`, `lab.py`).
- A block without a baseline goes whole, and again once something later is confirmed without it. By reading, each small datagram that is confirmed lets all the large ones go again; not shown yet.
- D-VLJP2HYTE7DP36G7: a player is sent the battle only while they confirm it, and then all they are owed at once.
- Our datagrams hold 1,200 bytes at most, which nearly every way carries, so the case is rare. What is common, loss on Wi-Fi, must not pay for it.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Landed on main as 6567d739. Closes.

## Evidence
The probes, their results and what was written down beforehand as disproof are on the shelf, joins/deaf-player-trial/.
- A line that drops every datagram over 600 bytes, real programs: 4581 kbit in each second before; after the mend 2453 in the busiest second and 439 in the mean from the third second on. The last mends came after that trial and were tried in the simulated line alone: 2.47 Mbit at most. The worst second found in any case is 2.39 to 2.47 Mbit, the budget 3.0.
- Once the large datagrams arrive, the whole battle is there within 1.3 s.
- Loss of 0, 10 and 30 %, 100 and 200 ms there and back, 60 and 30 takings a second, 100 seeds each: the means are main's or a little better (after a cut of 3 s 1102 ms before and 1068 after, 1702 and 1649). Single seeds move by up to 1.9 s both ways, since confirmations go in another order. The bound written down before, no seed later, is thus broken for single seeds and holds for the mean: 600 more seeds differ by 21 ms at most.
- A player on a faultless line who stands far from everybody was sent 89 kB a second where 51 do, and 345 at 20 frames a second; now 51 and 54, and no block goes whole again.
- bench:net, 8 players: 0.482 Mbit/s in the mean and 0.754 at worst before, 0.484 and 0.756 after.
- Reviews by GPT 6.3 astra: joins/reviews/deaf-player-r1.md and -r2.md on the shelf. The second found nothing at medium or above.
- On de8ed2ea, with main merged in: mise run check passed, check:traps 666 passed. On 2131067b: smoke, net:hash and save:resume passed. Windows run 53128152925 passed on 01fd20ca, which lacks only the merge of the crash change.
- A player whose way there and back takes more than about 2.1 s may come to be rationed.

## Harvest
- [x] decision: D-ZQKWEDUTD6SUH5CU
- [x] learning: L-S4WC6AIEBLZPS2IM
- [x] backlog: the client's 32 kB a second up, noted on B-T5JI6WSLC3UPJU4J
- [x] dropped: credit is judged against the next tick and not the next snapshot, which the shipped cadence makes the same
- [x] dropped: the client goes through all it owes to find what is unsaid; no cost a player sees was found
