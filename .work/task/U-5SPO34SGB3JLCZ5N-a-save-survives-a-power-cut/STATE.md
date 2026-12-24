---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - A save is on the disk before it takes the place of the one before it, so a power cut leaves the old save or the new one, whole
  - A host refuses to go on from a save made under another seat map, and says that the seats differ
---

# task/a-save-survives-a-power-cut

## Purpose
A host's save is all that carries a long battle over a crash or an evening's break. Today a power cut soon after a save can leave a file of the right name with nothing in it, the one before it already gone.

## Scope
In: writing the file through to the disk before the rename, and the rename itself; what the host's save says of the seat map it was made under, and its refusal.
Out: a Windows host's save as its console is closed, which waits with the rest of Windows (B-665L75EVPCBA3PMO); older saves (B-DZHNE6KKTZKTJ2SC).

## Context & constraints
- `write_file` in core/save/battle.pmr writes beside the save and renames; nothing asks the system to put the bytes on the disk first.
- The save is written on the host's own thread between two ticks, so the time the disk takes is time the battle stands still. If that is felt, the way out is part of this task.
- The seat map is not part of the content digest. A save is refused today only when the number of seats differs, so one resumed under a map of the same size hands players other formations.

### Origin
Promoted from backlog: B-BNSNW7CJ75K47F4X Harden the host's save: fsync, Windows console close, and what the digest covers. Its last point, the dev loop's digest after a mixed reload, has been mended since.

## Next
Every criterion holds: finalize and close.

## Evidence
- On main as 8d269f7, the tree the checks ran on: check 161 and 106 passed, net:hash the three expected hashes, save:resume, and smoke at the second try (the first ran at a load of 85, where one frame took 4.2 s and the client gave the host up).
- On the disk first: a trace shows write, sync, rename, sync of the folder; the reviewer failed each step in turn and killed the host in the middle of a write, and the old or the new save was whole each time. A power cut itself was not staged, and the Windows half is compiled, never run.
- Seat map: a save under a moved avatar, the other side or other formations is refused with 'the seats differ' (kept test, fails without the check).
- The battle's hold per save: median 7.5 ms before the last mend and 4.9 after, 40 interleaved rounds at a load of 30 to 37; a host saving every second made 27 saves and went on from the last. The lead found the server's pointer to its writer aimed at a copy and mended it (d18a7e6).

## Harvest
