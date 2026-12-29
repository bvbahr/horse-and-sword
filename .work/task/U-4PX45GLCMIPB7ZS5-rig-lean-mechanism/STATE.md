---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - core/shapes/poses.pmr loads optional leans {limb, from_deg, to_deg} (including like/without inheritance and lean_share), rejecting missing/unknown fields, non-root limbs, invalid degree bounds (from_deg < 0, to_deg > 180, to_deg <= from_deg), unmounted bodies, or without dropping an inherited lean limb with reader::Invalid; dev/fit_arms compiles cleanly and preserves/checks leans parity
  - core/battle/forms.pmr#part_of classifies IdlePart.Head as Part.Head before checking limb == "trunk", with zero content/ edits and bit-identical net:hash and forms.pmr digest on shipped content
  - client/{battle_view,poses,glide,pose,served,observer}.pmr plumb rider-vs-horse trunk_yaw (exact for local mounted player and observer; 0.0 default for remote agents, zero wire change), scale the lean limb by lean_share with outer R_y(trunk_yaw) rotation (including rot_y(trunk_yaw, scaled.shift)), turn trunk smoothly at rest without snap, and preserve the non-leaning fast path (L-5REH3S6WUC66HPSC) and culling reach_of soundness (D-T35VGH4NM46SFMPL)
  - Unit and proof tests in core/shapes/poses_test.pmr, core/battle/forms_test.pmr, client/poses_test.pmr, client/pose_test.pmr, and dev/fit_arms verify all invalid leans rejections, lean_share <= 1e-5, Head-on-trunk Part.Head baking, client-vs-forms corner gap <= 5.0 mm at full lean, rearing + full lean <= 1.0 deg trunk pitch error with unrotated banner, live-to-corpse death continuity <= 5.0 mm mid-lean, and leans-aware proof helpers; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-mechanism

## Purpose
Add pure-code engine support for mounted rig leaning (`leans`) and rider-vs-horse `trunk_yaw` view/posing plumbing, plus fix `core/battle/forms.pmr#part_of` so `IdlePart.Head` blocks mounted on `trunk` bake as `Part.Head`. This unblocks Step 8 of `slice/s-weapon-lengths` (mounted standard bearer one-handed sword) cleanly without changing any shipped content or wire format.

## Scope
In: `core/shapes/poses.pmr` (`Lean`, `Rig.leans`, `lean_share`, `like`/`without` inheritance, fail-closed validation), `core/battle/forms.pmr#part_of` (`Head`-before-`trunk` fix), `client/{battle_view,poses,glide,pose,served,observer}.pmr` (`AgentView.trunk_yaw`, `Glide.trunk_yaw`, scaled lean + outer `R_y(trunk_yaw)` rotation, rest-state trunk turn without snap, zero-cost non-leaning fast path), `dev/fit_arms/{emit,check}.pmr` parity + test literal updates, and synthetic unit/proof tests (`core/shapes/poses_test.pmr`, `core/battle/forms_test.pmr`, `client/{poses,pose}_test.pmr`, `dev/fit_arms/*_test.pmr`).
Out: Any edits under `content/` (deferred to Task B `task/mounted-bearer-sword`); net snapshot wire replication of remote mounted `trunk_yaw` (kept at `0.0` default in Task A, Option 3 to be proposed on Task B's owner sheet); changes to `core/battle/melee.pmr` or `core/battle/sim.pmr`.

## Context & constraints
- Design and measurement report: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` (§2.1–§2.5, §3.1, §3.3 Task A).
- Cornerstone `D-IXVTAKKSGLMVXCRF`: code holds mechanisms, content holds values; zero `content/` edits and bit-identical `net:hash` / `forms.pmr` digest on shipped content.
- `L-5REH3S6WUC66HPSC`: non-leaning rigs and non-lean limbs keep the zero-cost precomputed-spin fast path.
- `D-T35VGH4NM46SFMPL`: `client/pose.pmr#reach_of` culling bound must stay sound under `leans` + `trunk_yaw`.
- `D-ENMXGY6ZVKDLQPSP`: `core/battle/forms.pmr` bakes `leans` rigs at full lean deterministically (zero `libm`, zero `BAKE_BYTES_MOST` growth) and `client/pose_test.pmr` proof tests verify `< 5.0 mm` agreement at `(heading - to_rad, trunk_yaw = +to_rad)`.

## Next
Dispatch coder in isolated worktree `rig-lean-mechanism` off `main`, then verify gates and send to `astra` for independent review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
