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
  - Unit and proof tests in core/shapes/poses_test.pmr, core/battle/forms_test.pmr, client/{poses,glide,pose,served,observer}_test.pmr, and dev/fit_arms verify all invalid leans rejections, lean_share <= 1e-5, non-finite trunk_yaw safety, Head-on-trunk Part.Head baking, baseline-vs-branch forms digest parity, same-origin client-vs-forms agreement <= 5.0 mm on non-leaning poses plus explicitly labelled pivot-relative full-lean agreement <= 5.0 mm (zero multi-pose target stitching, asserting the exact same-origin seat-lever offset), world-space rearing + full lean trunk orientation <= 1.0 deg (both yaw signs, zero double-pitching, unrotated banner), live-to-corpse death continuity <= 5.0 mm mid-lean, snap-free discrete rest-yaw and rest_within_m transitions, and adversarial bounded-glide culling <= shift_most/kind_reach; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-mechanism

## Purpose
Add pure-code engine support for mounted rig leaning (`leans`) and rider-vs-horse `trunk_yaw` view/posing plumbing, plus fix `core/battle/forms.pmr#part_of` so `IdlePart.Head` blocks mounted on `trunk` bake as `Part.Head`. This unblocks Step 8 of `slice/s-weapon-lengths` (mounted standard bearer one-handed sword) cleanly without changing any shipped content or wire format.

## Scope
In: `core/shapes/poses.pmr` (`Lean`, `Rig.leans`, `lean_share`, `finite_yaw`, `pose_shift_most`, `like`/`without` inheritance, fail-closed validation), `core/battle/forms.pmr#part_of` (`Head`-before-`trunk` fix), `client/{battle_view,poses,glide,pose,served,observer}.pmr` (`AgentView.trunk_yaw`, `Glide.trunk_yaw`, scaled lean + outer `R_y(trunk_yaw)` rotation, frame-consistent bounded glide shifts, snap-free rest-state trunk turn, non-finite yaw guard, zero-cost non-leaning fast path), `dev/fit_arms/{emit,check}.pmr` parity + test literal updates, and synthetic unit/proof tests (`core/shapes/poses_test.pmr`, `core/battle/forms_test.pmr`, `client/{poses,glide,pose,served,observer}_test.pmr`, `dev/fit_arms/*_test.pmr`).
Out: Any edits under `content/` (deferred to Task B `task/mounted-bearer-sword`); net snapshot wire replication of remote mounted `trunk_yaw` (kept at `0.0` default in Task A, Option 3 to be proposed on Task B's owner sheet); changes to `core/battle/melee.pmr` or `core/battle/sim.pmr`; 2-DOF horse-heading + rider-yaw `forms.pmr`/`contact.pmr` origin adjustment (deferred to `slice/s-contact-hits` `5m`).

## Context & constraints
- Design and measurement report: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md` (§2.1–§2.5, §3.1, §3.3 Task A).
- Cornerstone `D-IXVTAKKSGLMVXCRF`: code holds mechanisms, content holds values; zero `content/` edits and bit-identical `net:hash` / `forms.pmr` digest on shipped content.
- `L-5REH3S6WUC66HPSC`: non-leaning rigs and non-lean limbs keep the zero-cost precomputed-spin fast path.
- `D-T35VGH4NM46SFMPL`: `client/pose.pmr#reach_of` culling bound must stay provably sound under `leans` + `trunk_yaw` and repeated interrupted glides (`||off.shift|| <= 2 * pose_shift_most`, `||drawn.shift|| <= shift_most`).
- `D-ENMXGY6ZVKDLQPSP`: `core/battle/forms.pmr` is currently a 1-DOF single-heading table and bakes `leans` rigs at full lean deterministically (zero `libm`, zero `BAKE_BYTES_MOST` growth). For mounted riders with non-zero `seat.z` (`-0.1 m`), 2-DOF client poses (`horse_heading = face - to_rad`, `trunk_yaw = +to_rad`) match `forms.pmr` within `<= 5.0 mm` **pivot-relatively** (`lean_aligned_origin`), differing at the same agent origin by the exact rigid seat-lever offset `||(R_y(face) - R_y(face - to_rad)) * (seat + lean.joint)||` (`84.5 mm` at `50°`). Same-origin world-space agreement holds on all non-leaning poses without pose stitching; 2-DOF mounted contact alignment is harvested for `slice/s-contact-hits` (`5m`).

## Next
Address all 6 `astra` Round 1 findings (`H1`, `H2`, `M1`, `M2`, `L1`, `L2`) in Fix Round 1 and rebase onto `main`, then run `astra` Verification Pass 1.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
- [ ] backlog: Mounted 2-DOF contact origin alignment for `slice/s-contact-hits` (`5m`) — `seat.z = -0.1 m` shifts rider waist pivot by `||(R_y(horse_heading) - R_y(face)) * (seat + lean.joint)||` (`84.5 mm` at `50°`, `~100 mm` at `60°`) relative to 1-DOF single-heading `forms.pmr`
- [ ] learning: `stand_again` must restore `last.trunk_yaw = tracks[index].glide.trunk_yaw` because `served.pmr` and `observer.pmr` emit `0.0` for dead agents
- [ ] learning: `dev/fit_arms/emit.pmr#materialize_like_rig` keeps an explicit key allowlist that must stay in sync with `core/shapes/poses.pmr` rig keys (`leans`)
