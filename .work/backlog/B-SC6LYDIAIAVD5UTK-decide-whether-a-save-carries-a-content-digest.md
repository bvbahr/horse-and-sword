---
created: 2026-12-19
needs: owner
---

# B-SC6LYDIAIAVD5UTK Decide whether a save carries a content digest

## Why
Whether a save may run on unit numbers other than the ones it was made under decides what save and resume promises players.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Today a save binds to the content it is restored into by counts, and by each formation's side, unit id and agent count (core/save/battle.pmr#restore); unit numbers are not bound, so a save moves onto edited numbers. Two sides: a dev loop wants to move onto edited unit numbers, which a digest would refuse; a host session with save and resume (D-Y2CTB5SOQUWWXMAL) may not want a save to run on numbers other than the ones it was made under. Could also be a flag the dev loop sets rather than all-or-nothing. The owner's call.
