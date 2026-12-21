---
created: 2026-12-21
---

# B-P4TQBTI7RUQVEN3Z Content composition: extends and remove, within a pack and across a mod stack ## Why
The owner expects, on 2026-12-21, that content will need "extends" and "remove" at some point. "extends" makes an entry from another one with changed fields, such as a unit from a base soldier, so blocks are not copied between files. "remove" lets a mod take an entry out of the pack below it. These operations belong in the content format itself, not in an authoring language (see the item on a generated JSON Schema).

## Done-when
- A content entry can name another entry to extend and override some of its fields, and the loader resolves it before the load-time check
- A mod pack layered on the base pack can override, extend or remove an entry by id, and the result is one resolved document set
- A cycle, or extending or removing an entry that does not exist, is refused with the file and key at fault
- Host and client agree on the resolved content, through the content digest or one that follows the resolved set

## Notes
This takes over the "mod-stack merging" half of B-C3TX262V7JG6JXRT. Open design calls, for the owner when the item starts:
- does "extends" merge deeply or replace whole fields;
- how are list fields merged;
- how do mods order (load order, or declared dependencies)?

Wait to start this until real copying appears in content, or a second pack exists.

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
TODO
