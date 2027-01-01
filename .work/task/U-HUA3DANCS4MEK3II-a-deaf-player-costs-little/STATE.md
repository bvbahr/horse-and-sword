---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - What goes to a player who confirms only what comes in small datagrams stays within net.json's budget in every second, and is less once it is plain that the rest does not arrive
  - A player on a line that loses up to three datagrams in ten, or takes 200 ms there and back, has the whole battle as soon as today, at the join and after a cut
  - Once the large datagrams do arrive, such a player has the whole battle within about two seconds
  - Each has a test that fails without the change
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
The coder shows the cause, then mends it.

## Evidence

## Harvest
