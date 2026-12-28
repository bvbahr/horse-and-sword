---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Only the newest blow's verdict is shown in first and third person
  - Crosshair.read checks strokes across UI sizes and names the failing sign and stroke on refusal
---

# task/newest-blow-verdict

## Purpose
Ensure first- and third-person blow feedback only ever shows the verdict of the player's newest released blow (never letting a late verdict from an earlier blow masquerade as the next blow's verdict), and harden `Crosshair.read` so stroke-overlap checks run across all UI sizes and name the failing sign and stroke on refusal.

## Scope
In: `core/net/fighter.pmr` / `client/served.pmr` (tie displayed verdict `Flash` to the newest released blow's id and reset cleanly on embodiment/new release so stale verdicts never show for a newer blow in first or third person, plus verify miss vs pending-verdict handling and regression tests), and `client/crosshair.pmr` (check `hit` and `blocked` strokes against arms/gap at every shipped UI scale, naming the failing sign and stroke index on refusal, plus `client/crosshair_test.pmr`).
Out: redesigning crosshair art or third-person verdict bar visuals (`D-CCUSDF3KVZWTDFSK`, `D-F5DKX2I3LIIYXQX3`), wire protocol changes unless genuinely required, body reactions/sound (`B-VIBGCA6F5CZFJUB4`).

## Context & constraints
- `D-CCUSDF3KVZWTDFSK`: in first person, the player's own blow verdict is shown at the crosshair (red wedges for hit, pale shield for blocked, nothing for miss); third person keeps its bar over the avatar (`D-F5DKX2I3LIIYXQX3`).
- `core/net/fighter.pmr`: `Fighter` already stamps each released blow with its event id (`Awaited.id`) and returns `Ruled.id` in `News.verdicts`; `client/served.pmr#heed` currently unconditionally overwrites `served.ruled` with any arriving verdict without checking whether a newer blow has already been released, and `served::ruling` only hides `served.ruled` while `winding` is true.
- `client/crosshair.pmr#Crosshair.read`: currently validates `under(&hit)` / `under(&blocked)` only at scale `1.0` (`sized_px` rounding at other UI scales can still overlap arms/gap) and prints a generic error naming neither sign nor stroke. Check all supported UI sizes (`client/main.pmr` / `client/options` / UI size module).
- Preserve all existing verdict telemetry (`fought.hit/blocked/missed/early`, `ruled_ns`, `stops.rule`, `judged` log) for every verdict that arrives even when an older blow's late verdict is suppressed from the HUD flash!

### Origin
Promoted from backlog: B-S3YUMHQXR7HPCYRF Tell only the newest blow's verdict and check Crosshair.read strokes

### Why
A verdict arriving while the next blow swings is currently shown as that blow's once it lands (in first and third person), a miss cannot be distinguished from a verdict not yet received, and the stroke check in Crosshair.read checks size 1 only and names neither sign nor stroke.

### Done-when
- Only the newest blow's verdict is shown in first and third person
- Crosshair.read checks strokes across UI sizes and names the failing sign and stroke on refusal

### Notes
Harvested from U-6UJJ33QGIXOEAF2H (task/own-blow-told).


## Next
Launch Slot 1 coder (`neon-xhigh`) in worktree `gpc21:/scratch/agent1/horse-and-sword/newest-blow-verdict` to fix newest-blow verdict tracking and `Crosshair.read` multi-size stroke validation.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
