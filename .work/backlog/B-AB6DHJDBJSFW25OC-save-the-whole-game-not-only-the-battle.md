---
created: 2026-12-19
---

# B-AB6DHJDBJSFW25OC Save the whole game, not only the battle

## Why
Host sessions with save and resume (D-Y2CTB5SOQUWWXMAL) need the whole game saved; only the battle is today.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Campaign, parties and the host's session are out of the s-loop slice. core/save/bytes.pmr is the shared part (versioned tag, checked reads, finite floats, refusals with reasons) for the rest to build on. Ties to D-Y2CTB5SOQUWWXMAL.
- The save codec moved from core/save/bytes.pmr to core/bytes.pmr (s-battle-save); the save header is core/save/header.pmr.
