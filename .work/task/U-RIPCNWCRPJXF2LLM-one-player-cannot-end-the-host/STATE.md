---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - A send that fails for one player is counted and told, and the host goes on serving the others; a player who stays out of reach loses the seat to the AI as a silent one does
  - A datagram longer than the buffer is dropped, never decoded
  - A command whose numbers a save cannot hold is refused as it is read, so a host that took any client's commands can always be resumed
---

# task/one-player-cannot-end-the-host

## Purpose
The next playtest is several people on several machines. As it stands one of them can end the evening for all: a send the system refuses for one address ends the host's run, and a client that sends a number past 2^31 leaves the host with a save it cannot resume from.

## Scope
In: what the host does with a failed send or receive, the socket shim's cut datagrams, the range of the numbers a command brings.
Out: floods and strangers (B-ZKFYLQWY6ML4LXL5), buffer sizes (B-5I4LN2D23MH7D6K4), the client's own handling of a dead link.

## Context & constraints
- Every send in core/net/serve.pmr returns its failure up to `play`, which ends the run.
- The host reads a command's `newest` and the stance's `number` as unsigned 32 bits and keeps them in a save that holds them up to 2^31-1.
- A socket that is truly dead must still end the host, with its save written: the failure of one address and the failure of the socket are different things.

### Origin
Promoted from backlog: B-FEDH75FWXUILKC3R Sort UDP socket errors into a dropped datagram and a dead socket, with B-KOEJRBBT3XPMIBF7 Range-check the uplink's counters before they reach a save.

## Next
Every criterion holds: finalize and close.

## Evidence
- On main as eceddd6: check 159 and 106 passed on the second run (the first ran into the time limit of the shipped tactical flank test, B-QG5FPAOWZ6WP2KQH, which this work does not touch), net:udp and save:resume passed; net:hash and smoke passed on the same code before the merge.
- Failed sends, in a network namespace: one player's address removed ended the host before; now the other keeps receiving about 420 datagrams a second, the host says it once, and the lost player's seat goes to the AI after 3 s of silence. A player heard but out of reach keeps the seat (backlog).
- Cut datagrams: 2048 bytes are taken, 2049 and more dropped, where a 3000-byte one used to be decoded. Numbers: 2^31 in either field made the host panic at its next save; now the command is refused, and the greatest number taken is saved and resumed (kept test, fails without either check).
- Independent review: merge; 5,284 commands at the edges of every field, 4,000 mutated ones, unanswerable senders and links cut one way and both did not end or stall the host. What it found is below medium and in the backlog. The Windows half is compiled and read, never run.
- One number is left that no single command can push too far, only some 134 million events of one seated player, many minutes of a flood: with the floods, B-ZKFYLQWY6ML4LXL5.

## Harvest
