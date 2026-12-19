---
created: 2026-12-19
---

# B-SC6LYDIAIAVD5UTK A save carries a content digest: the dev loop moves onto edited numbers, a host session refuses them unless the host agrees

## Why
Whether a save may run on unit numbers other than the ones it was made under decides what save and resume promises players.

## Done-when
- A save carries a digest of the content it was made under
- The dev loop restores a save onto edited unit numbers
- A host session refuses a save whose content changed, with a reason, unless the host agrees

## Notes
Today a save binds to the content it is restored into by counts, and by each formation's side, unit id and agent count (core/save/battle.pmr#restore); unit numbers are not bound, so a save moves onto edited numbers. Two sides: a dev loop wants to move onto edited unit numbers, which a digest would refuse; a host session with save and resume (D-Y2CTB5SOQUWWXMAL) may not want a save to run on numbers other than the ones it was made under. Could also be a flag the dev loop sets rather than all-or-nothing. The owner's call.
- owner (2026-12-19, sheet drive-calls/2026-12-19b): both modes. The dev loop restores onto edited unit numbers; a host session's save made before a content change is refused with a reason unless the host agrees. Cost accepted: a content digest in the save, two modes, a host prompt.
