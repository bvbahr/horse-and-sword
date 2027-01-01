---
created: 2027-01-01
---

# B-TXRQMY3FUNQJB2QY A host keeps to its budget for a player who gets only the small datagrams

## Why
A player whose way to the host loses every large datagram confirms only the little that comes in small ones, and the host goes on sending them as much as it can: 3.6 to 4.5 Mbit/s was measured, where `content/net` allows 3.0 for a player. On a host's upload at home it is taken from the friends who do play.

## Done-when
- What goes to a player who never confirms the whole battle stays within the budget, and less once it is plain that it does not arrive
- A player whose first snapshot only takes long still gets it as soon as today

## Notes
- Measured in U-BILHNLTHAI5356HU with a relay that dropped every datagram over 600 bytes: gpc21:/opt/coding/share/horse-and-sword/joins/trials/ (f2.py, lab.py).
- `core/net/snapshot.pmr#is_due_block` has the rule that keeps a block from being sent again while it is on its way: until something later is confirmed without it. By reading, each small datagram that is confirmed would then let all the large ones go again; not shown.
- Our datagrams hold 1,200 bytes at most, which nearly every way carries, so the case is rare. Smaller ones for such a player alone would bring them into the battle, at the price of another rule on the wire.
