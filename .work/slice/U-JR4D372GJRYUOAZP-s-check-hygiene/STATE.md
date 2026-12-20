---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - mise run check fails on a line whose first token is - or & continuing the line before
  - it accepts a & argument of a call split over lines (the line before ends in ( or ,), as in core/campaign/rules.pmr
  - The pre-commit check reuses one build folder, or removes its own when it ends (B-6FUBAF76652VJZNI)
---

# slice/s-check-hygiene

## Purpose
check refuses pomar's silent statement split, and the pre-commit check leaves no build folder behind (support work for every M1 slice)

## Scope
In: toolchain/check-line-starts.sh in check:static; the pre-commit snapshot path
Out: game code; a check inside pomar itself

## Context & constraints
The check is line based, not a parse: see the header of toolchain/check-line-starts.sh for what it does not cover.

### Origin
Promoted from backlog: B-K3GRPA7UU44GYTSH Make mise run check refuse a pomar line that continues the line before with a leading - or &

### Why
pomar 0.1.2 silently starts a new statement at such a line, even under --deny-warnings (L-QOMVWHCSGFUU5BKG); the evaluation names this check as what closes that risk until upstream warns.

### Done-when
- mise run check fails on a line whose first token is - or & continuing the line before
- it accepts a & argument of a call split over lines (the line before ends in ( or ,), as in core/campaign/rules.pmr

### Notes
None such is in the code today.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- Real tree: toolchain/check-line-starts.sh exits 0. A scratch copy of core/ with a planted `- 1` line after a `let`, and a `&x` line after a plain statement, exits 123 naming core/campaign/rules.pmr:238 and :244; a `- fine` line inside a raw string, a `(` in a comment and the `&` call arguments of rules.pmr pass.
- Pre-commit: the snapshot sits at a stable path per worktree (build/pre-commit/<hash of the worktree>), so mise's build folder is the same for every commit there; three commits through this hook left the folder count under /scratch/agent2/horse-and-sword at 67, 67, 67; the first added two (the pre-commit folder and this worktree's one build folder), the later ones none. Other sessions committing meanwhile were still on main's hook, whose absolute core.hooksPath this worktree also uses until the slice merges.

## Harvest
- [x] learning: (correctness, language) fold into L-QOMVWHCSGFUU5BKG: `pomar fmt --check` already rewrites `- 1` to `-1`, so only `-1`, `-x` and `&x` reach the line-start check
- [x] backlog: per-worktree build and snapshot folders under /scratch/$USER/horse-and-sword outlive their worktree; clean them up when the worktree is removed
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 absorbs B-6FUBAF76652VJZNI: Every commit's check runs in a fresh snapshot folder, and mise keys build output by the checkout's path, so each commit leaves a build folder under /scratch/$USER/horse-and-sword that nothing removes; about fifty piled up in one day. Seen in .githooks/pre-commit (the snapshot from mktemp) and mise.toml#HAS_OUT (config_root hashed).
- 2026-12-20 phase execute → finalize
